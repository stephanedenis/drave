# Session 62a94fc5 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `62a94fc5-79cc-4706-8e2c-f3f26ca0c46d` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 00:48 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 17 |
| Appels d'outils | 20 |
| Fichiers touchés | 1 |
| Commandes | 12 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-gist-appris-160.json` par script python ciblé (pas en entier). CPU uniquement.  OBJECTIF : écrire la fiche de résultat de la variante **R21 gist appris à résumés 160 jetons** à partir de `reports/r … [2284 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2564 caractères tronqués]

*20 appels d'outils.* Actions notables :

- bash — Vérifier présence et taille des fichiers sources
- bash — Résumer la structure du JSON R21 160 jetons
- bash — Extraire dispositif, résumés et pertes du JSON
- read
- bash — Inspecter les clés de details et resumes du JSON
- bash — Calculer troncature 160, fidélité et relation sceau/maison
- bash — Vérifier effectifs, troncature et relation sceau/maison
- bash — Chercher des références au run 160 jetons
- bash — Analyser relation, troncature et croisements de résultats
- bash — Lire le script de lancement et l'état git reports
- bash — Vérifier croisements fidélité/exactitude et effectifs
- bash — Calculer exactitude selon troncature et écarts de coût
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md`
- … et 3 autres

**Synthèse produite :**

⏵ Fiche R21 gist appris 160 jetons livrée

1. fait — R21 gist appris à résumés 160 j : 14/30 exacts (46,7 %) contre extractif 28/30 (93,3 %), perte résiduelle 46,7 pts mais +40 pts vs 64 j ; fidélité code 26/30 (86,7 %) ; 8/30 résumés S2 encore tronqués ; coût 1 146,7 contre 587,0 jetons ; relation « sceau/maison » par co-occurrence lexicale 14/30.
2. fichiers — créé `reports/rapport-r21-gist-appris-160.md` uniquement ; sources : `reports/r21-gist-appris-160.json`, `work/nuit-1218/prereg-r21-gist-appris-long.md`, `reports/rapport-r21-gist-appris.md`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist_appris.py --mesure --documents 30 --sections 12 --jetons-resume 160 --json reports/r21-gist-appris-160.json` ; JSON v1 2026-12-19, 30 docs, 6 bras, `gist_appris.correct=0.4667`, `fidelite_s2=0.8667`, perte `0.4666/0.3`.
4. contrôle négatif — `closed_book` 0/30 exact, 30/30 refus, 0 code inventé (pas de dénominateur 60 dans le JSON) ; `wrong_gist` 0/30 exact, 12/30 (40,0 %) codes inventés, 13/30 (43,3 %) refus.
5. ce qui pourrait le rendre faux — documents synthétiques à question unique, consigne « garde les entités et codes exacts » (compresseur guidé), auto-résumé par le même 3B, relation mesurée par co-occurrence lexicale, n=30, un modèle/graine/question, 8/30 résumés encore tronqués.
6. limites — non testé : budget de résumé >160 ou sans plafond, fidélité relationnelle pré-enregistrée, préfill/latence, juge humain, autres modèles/corpus/graines, cause du faible `full2`.
7. prochaine action — relancer la passe résumé sans plafond (ou >160) avec raison d'arrêt, ajouter une métrique relationnelle pré-enregistrée, élucider `full2`.
8. diff d'état — ligne pour en-cours : « R2.1 gist appris 160 j : 14/30 exacts (46,7 %) vs extractif 28/30 (93,3 %), perte résiduelle 46,7 pts ; fidélité code 26/30, 8/30 résumés encore tronqués ; coût 1 146,7 vs 587,0 ; contrôle OK ; fiche reports/rapport-r21-gist-appris-160.md. »
9. commit — aucun (pas de git add).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md` | 1 | 2 |

### Commandes exécutées (échantillon)

- **T1** Vérifier présence et taille des fichiers sources
- **T1** Résumer la structure du JSON R21 160 jetons
- **T1** Extraire dispositif, résumés et pertes du JSON
- **T1** Inspecter les clés de details et resumes du JSON
- **T1** Calculer troncature 160, fidélité et relation sceau/maison
- **T1** Vérifier effectifs, troncature et relation sceau/maison
- **T1** Chercher des références au run 160 jetons
- **T1** Analyser relation, troncature et croisements de résultats
- **T1** Lire le script de lancement et l'état git reports
- **T1** Vérifier croisements fidélité/exactitude et effectifs
- **T1** Calculer exactitude selon troncature et écarts de coût
- **T1** Vérifier les 10 premières lignes et l'état git

## 4. Mesures et résultats marquants

- **T1** `lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `> **Chiffre** : sur 30 documents, le gist appris à résumés 160 jetons donne **14/30 réponses exactes (46,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — perte résiduelle de **46,7 points** d`
- **T1** `> **Mesure** : JSON strict `reports/r21-gist-appris-160.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-19), 30 documents, 12 sections, 6 bras, `--jetons-resume 160` ; fidélité S2 au code **86,7 % `
- **T1** `> **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 12/30 (40,0 %) codes inventés, 13/30 (43,3 %) refus. Le JSON porte bien n = 30 par bras (0/30 `
- **T1** `> **Référence 64 jetons** : [`reports/rapport-r21-gist-appris.md`](rapport-r21-gist-appris.md) (2/30 contre 28/30, fidélité 13/30 = 43,3 %, 27/30 résumés tronqués) ; ses chiffres ne sont pas réécrits `

