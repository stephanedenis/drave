# Session e17851a3 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `e17851a3-aa3e-4b2d-ba57-a61aa8c506ac` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:20 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 21 |
| Appels d'outils | 31 |
| Fichiers touchés | 3 |
| Commandes | 27 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 60 min. **CONSIGNE DE CONTEXTE STRICT** : ne lis JAMAIS un fichier de plus de 120 lignes d'un coup ; utilise `grep -n`, `sed -n 'a,bp'` ou `python3 -c` pour inspecter les signatures ; pas de récit de tâtonnement. Écris ton outil tôt, puis itère.  OBJECTIF : A6.2 — mesurer si le payload d'experts quantifié (f16 ou int8 symétr … [3526 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 60 min. **CONSIGNE DE CONTEXTE STRICT** : ne l … [3806 caractères tronqués]

*31 appels d'outils.* Actions notables :

- bash — Vérifier présence des fichiers clés et taille outil
- bash — Lire les 35 premières lignes du rapport A6.2
- bash — Repérer classes, fonctions et constantes de l'outil
- bash — Lire fonctions d'octets et flux
- bash — Lire la classe ModeleDRVM
- bash — Lire collecter, decouper_slices et features
- bash — Lire politiques et eval_perplexite
- bash — Lire PolitiqueApprise
- bash — Lire entrainer_jeu et début mesurer
- bash — Lire mesurer première partie
- bash — Inspecter config et tenseurs FFN du modèle
- bash — Lire JSON strict et fin de l'outil
- bash — Lister et lire début tests A6.2 existants
- bash — Lire imports et constantes de l'outil
- … et 17 autres

**Synthèse produite :**

⏵ 1. fait — porte « qualité égale, coût ÷10 » NON atteinte vs routeur top-2 f32 ; ATTEINTE vs dense f32 ; int8/tenseur k=1 PPL 32,0441 (réf. 32,2952), flux 1 164 792 o/jeton = ÷7,9992 vs top-2 (9 317 376) et ÷31,9967 vs dense (37 269 504) ; f16 k=1 PPL 32,2533, flux 2 329 344 = ÷4 vs top-2, ÷16 vs dense.
2. fichiers — tools/a62_flux_quant.py, tools/tests/test_a62_flux_quant.py, reports/rapport-a6.2-flux-quant.md, reports/a6.2-flux-quant.json, work/a62-flux-quant/mesure.log.
3. mesure — `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s ; référence f32 exacte (PPL 32,2952, oracle top-2 35,987, flux 4 658 688/9 317 376/37 269 504, fidélité 0,9930) ; tests `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` → 11/11 OK en 7,0 s.
4. contrôle négatif — int2 k=1 PPL 57,8537 (÷31,99 vs top-2 mais qualité effondrée), poids aléatoires dégradés PPL 62,6681, déterminisme écart 0, modèle original intact bit-à-bit, refus nommés SCHEME_INCONNU/VALEUR_NON_FINIE/DIVISIBILITE_EXPERT/REFUS_NAN/REFUS_DIMENSION, JSON strict rejette NaN/Inf.
5. ce qui pourrait le rendre faux — un seul corpus, une seule graine, 1 024 jetons de test ; politique entraînée sur f32 évaluée en boucle fermée sur modèle quantifié ; quantification post-entraînement sans calibration ni réentraînement ; flux = compte d'octets sans mesure matérielle ; format ≤6,4 bits/paramètre ou routage k<1 par bloc changerait le verdict coût.
6. limites — non testé : modèle 11,8 M seulement, un corpus, 1 024 jetons de test, pas de run 30B, pas de latence/bande passante réelle, int2 contrôle seulement, une graine, échelles comptées 4 o/échelle.
7. prochaine action — mesurer int6/int4 groupés avec calibration ou réentraînement, ou réduire k par bloc/partager le payload, pour viser ÷10 vs top-2 f32 ; sinon acter que la quantification f16/int8 seule ne l'atteint pas.
8. diff d'état — A6.2 flux quantifié : f16 k=1 PPL 32,2533 ÷4 vs top-2 ; int8 k=1 PPL 32,0441 flux 1 164 792 o/jeton ÷8 vs top-2, ÷32 vs dense ; porte ÷10 non atteinte vs top-2, atteinte vs dense ; contrôles et tests verts.
9. commit — aucun
10. blocage — aucun

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_flux_quant.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_flux_quant.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-flux-quant.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Vérifier présence des fichiers clés et taille outil
- **T1** Lire les 35 premières lignes du rapport A6.2
- **T1** Repérer classes, fonctions et constantes de l'outil
- **T1** Lire fonctions d'octets et flux
- **T1** Lire la classe ModeleDRVM
- **T1** Lire collecter, decouper_slices et features
- **T1** Lire politiques et eval_perplexite
- **T1** Lire PolitiqueApprise
- **T1** Lire entrainer_jeu et début mesurer
- **T1** Lire mesurer première partie
- **T1** Inspecter config et tenseurs FFN du modèle
- **T1** Lire JSON strict et fin de l'outil
- **T1** Lister et lire début tests A6.2 existants
- **T1** Lire imports et constantes de l'outil
- **T1** Lire fin de mesurer pour structure
- **T1** Vérifier références JSON A6.2 et durée
- **T1** Vérifier GPU et répertoires work/tests
- **T1** Lire suite tests A6.2 existants
- **T1** Compiler le nouvel outil et vérifier version Python
- **T1** Repérer la f-string imbriquée
- **T1** Exécuter la mesure complète quantification/flux
- **T1** Corriger et exécuter les tests unitaires
- **T1** Exécuter les tests avec unittest
- **T1** Corriger attentes de tests et relancer
- **T1** Vérifier le JSON strict et extraire les chiffres clés
- **T1** Vérifier fichiers créés et état git
- **T1** Corriger le rapport, vérifier les 10 premières lignes et relancer les tests

## 4. Mesures et résultats marquants

- **T1** `> 47,28 Mo), une politique linéaire apprise par bloc à partir de l'**état d'entrée`
- **T1** `> du routeur + position** retrouve le routage oracle à **99,3 % (top-1)** et`
- **T1** `> **99,6 % (recouvrement top-2)** ; au budget **k = 1 expert/jeton/bloc**, elle`
- **T1** `(47 Mo, échantillon 256/128/128 jetons, seq 64, 60 époques, JSON en tmpdir)`
- **T1** `47,28 Mo, 6 blocs, d_model 224, 8 experts, top-2, fenêtre 256, bytes) ;`
- **T1** ``work/flux-a6.2/routage30.txt` (8 jetons × 8 experts, couche 0) est comptée`
- **T1** `# --- perplexité en boucle fermée sur test (8 séquences × 128) ---`

