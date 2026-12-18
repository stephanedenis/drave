# Session 778e3881 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `778e3881-ad18-4228-9a49-dc9ad5c4a5c9` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:39 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 47 |
| Appels d'outils | 50 |
| Fichiers touchés | 0 |
| Commandes | 49 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les fichiers par petits blocs (≤ 80 lignes par appel d'outil, avec `cat >>` ou edits successifs) et exécute un premier noyau minimal tôt ; ne génère jamais 300 lignes d'un coup. Ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep`).  OBJECTIF (suite A6.2, après `reports/rapport- … [3099 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les … [3379 caractères tronqués]

*50 appels d'outils.* Actions notables :

- bash — Lister fichiers et tailles clés
- bash — Lister points d'entrée des modules
- bash — Lire en-tête de a62_flux_quant.py
- bash — Lire début du rapport a6.2 flux quant
- bash — Lire fonctions de coût et quantification
- bash — Lire le début de mesurer()
- bash — Lire ModeleDRVM et collecter
- bash — Lire signatures slices, politique, PPL, entraînement
- bash — Lire structure des tests existants
- bash — Lire suite de mesurer()
- bash — Lire fin de mesurer, résumé et CLI
- bash — Lire dégradation aléatoire et vérifier fichiers
- bash — Lire fin de structure tests existants
- bash — Écrire en-tête et constantes du module
- … et 36 autres

**Synthèse produite :**

⏵ 1. fait — chiffre : int4 groupé G=32 (k=1, top-1 appris) atteint la porte ÷10 vs top-2 f32 : PPL test 32,4768 ≤ 32,618152 (1,01 × 32,2952), flux 727 920 o/jeton ≤ 931 737,6 (÷12,80 vs top-2, ÷51,20 vs dense) ; int6 G=64 PPL 32,4714 mais flux 946 320 (÷9,85, échec) ; int6 G=16/32 flux 1 164 672/1 019 088.
2. fichiers — chemins : `tools/a62_flux_int6.py`, `tools/tests/test_a62_flux_int6.py`, `reports/rapport-a6.2-flux-int6.md`, `reports/a6.2-flux-int6.json`, `work/a62-flux-int6/` ; aucun fichier existant modifié.
3. mesure — commande + résultat : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json` → 14,462 s, JSON strict 8 régimes ; `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v` → 10 tests OK (6,2–6,6 s).
4. contrôle négatif — ce qui échoue : int2 G=32 PPL 35,4535 (+9,78 %) ; poids aléatoires PPL 62,6681 (+94,05 %) ; déterminisme 0 ; référence f32 reproduite ; original intact SHA ; 13 refus nommés ; JSON strict rejette NaN/Inf.
5. ce qui pourrait le rendre faux : marge qualité int4 faible (0,43 %, IC95 ΔNLL inclut 0), un seul corpus/graine, 1 024 jetons de test, politique entraînée sur f32, PTQ sans calibration, débit = compte d'octets non matériel.
6. limites — non testé : petit modèle 11,8 M, un corpus, 1 024 jetons, PTQ naïf, pas de run 30B, pas de latence, une seule graine.
7. prochaine action : qualifier int4_g32 sur autres graines/corpus avec calibration/réentraînement, mesurer latence/coût réel des échelles, puis 30B ; tester int6 G=128/partage d'échelles.
8. diff d'état — ligne pour en-cours : A6.2 flux int6/int4 groupé mesuré (outil `a62_flux_int6.py`, JSON strict, 10 tests verts) ; int4 G=32 atteint la porte ÷10 vs top-2 (PPL 32,4768, flux 727 920) ; int6 G=64 échoue le flux (946 320) ; contrôles int2 35,4535, aléatoire 62,6681 ; limite 11,8 M/PTQ.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Lister fichiers et tailles clés
- **T1** Lister points d'entrée des modules
- **T1** Lire en-tête de a62_flux_quant.py
- **T1** Lire début du rapport a6.2 flux quant
- **T1** Lire fonctions de coût et quantification
- **T1** Lire le début de mesurer()
- **T1** Lire ModeleDRVM et collecter
- **T1** Lire signatures slices, politique, PPL, entraînement
- **T1** Lire structure des tests existants
- **T1** Lire suite de mesurer()
- **T1** Lire fin de mesurer, résumé et CLI
- **T1** Lire dégradation aléatoire et vérifier fichiers
- **T1** Lire fin de structure tests existants
- **T1** Écrire en-tête et constantes du module
- **T1** Ajouter validations et quantification groupée
- **T1** Ajouter formule d'octets groupée et flux
- **T1** Tester formule et quantification sur modèle réel
- **T1** Corriger broadcasting et retester quantification
- **T1** Ajouter quantification modèle et utilitaires
- **T1** Ajouter début de mesurer() : chargement et politique
- **T1** Nettoyer ligne redondante nom_det
- **T1** Ajouter modèles quantifiés et évaluation PPL
- **T1** Ajouter calcul des résultats par régime
- **T1** Ajouter verdict explicite et seuils
- **T1** Ajouter refus nommés et vérification original intact
- **T1** Ajouter bloc contrôles et référence f32
- **T1** Ajouter dispositif détaillé au résultat
- **T1** Ajouter limites, prochaine action et assemblage JSON
- **T1** Ajouter résumé texte lisible
- **T1** Ajouter CLI et vérifier compilation
- **T1** Exécuter la mesure complète et écrire le JSON
- **T1** Lire la fin des tests existants pour le motif CLI
- **T1** Localiser champs de portes à harmoniser
- **T1** Harmoniser portes combinées et résumé
- **T1** Créer tests : helper et formule d'octets
- **T1** Ajouter tests flux réel et quantification 1D
- **T1** Corriger assertion erronée du test groupe partiel
- **T1** Ajouter tests tenseur, int2 et copie modèle
- **T1** Ajouter tests refus nommés et JSON strict
- **T1** Ajouter test CLI borné et verdict JSON
- … et 9 autres

## 4. Mesures et résultats marquants

- **T1** `* modèle `work/n2h/base-propre.drvm` (47,28 Mo, f32, DRVM v0) ;`
- **T1** `flux de référence **9 317 376 o/jeton** (top-2, 6 blocs × 2 experts × 776 448 o), donc cible`
- **T1** `apprise top-1 (**32,2952**), avec ΔNLL apparié et IC bootstrap 95 % (1 000 tirages). La`
- **T1** `par bloc et par tenseur, 5×4 = 20 o/bloc = **120 o/jeton** à k=1) → k=1 : 1 164 672 + 120 =`
- **T1** `| controle_f32_appris_top1 | f32 | 1 | 4 658 688 | 2,00 | 8,00 | **32,2952** | 0,00 % | oui | non | non |`
- **T1** `| controle_f32_oracle_top1 | f32 | 1 | 4 658 688 | 2,00 | 8,00 | 32,3924 | +0,30 % | oui | non | non |`
- **T1** `| controle_f32_oracle_top2 | f32 | 2 | 9 317 376 | 1,00 | 4,00 | **35,9870** | +11,43 % | non | non | non |`
- **T1** `| f16_appris_top1 | f16 | 1 | 2 329 344 | 4,00 | 16,00 | 32,2533 | −0,13 % | oui | non | **OUI** |`
- **T1** `| int8_par_tenseur_appris_top1 | int8/tenseur | 1 | 1 164 792 | 7,9992 | 31,9967 | **32,0441** | −0,78 % | oui | non | **OUI** |`
- **T1** `| int8_par_expert_appris_top1 | int8/expert | 1 | 1 164 792 | 7,9992 | 31,9967 | 32,3426 | +0,15 % | oui | non | **OUI** |`
- **T1** `| f16_appris_top2 | f16 | 2 | 4 658 688 | 2,00 | 8,00 | 35,4207 | +9,68 % | non | non | non |`
- **T1** `| int8_par_tenseur_appris_top2 | int8/tenseur | 2 | 2 329 464 | 3,9998 | 15,9992 | 35,6593 | +10,42 % | non | non | non |`
- **T1** `| int2_par_tenseur_appris_top1 | int2 | 1 | 291 288 | 31,9868 | 127,9473 | 57,8537 | +79,14 % | non | non | non |`
- **T1** `| poids_aleatoires_appris_top1 | poids aléatoires | 1 | 4 658 688* | 2,00 | 8,00 | 62,6681 | +94,05 % | non | non | non |`
- **T1** `int2 {'perplexite_test': 35.4535, 'delta_nll_vs_controle_f32_appris_top1': {'delta_moyen': 0.0933, 'ic95_bas': 0.01508, 'ic95_haut': 0.16888}, 'chute_confirmee': True, 'critere': 'PPL_int2 > 32.618152`
- **T1** `rand {'perplexite_test': 62.6681, 'delta_nll_vs_controle_f32_appris_top1': {'delta_moyen': 0.66293, 'ic95_bas': 0.54842, 'ic95_haut': 0.77195}, 'chute_confirmee': True, 'critere': 'PPL_poids_aleatoire`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : """Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).  Couvre :   * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),     sur un modèle synthétique par
- **T1** : modules ok True int6_g16 1164672 1164672 8.0 8.0 48528 int6_g32 1019088 1019088 9.1429 7.0 24264 int6_g64 946320 946296 9.8459 6.5002 12136 int4_g32 727920 727920 12.8 5.0 24264 int2_g32 436752 436752

