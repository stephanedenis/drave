# Session 4d47d0b0 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4d47d0b0-17d9-41f5-a045-508e97833420` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:40 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 44 |
| Appels d'outils | 64 |
| Fichiers touchés | 3 |
| Commandes | 44 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n 'a,bp'`), n'ouvre aucun gros JSON/npz avec read (python -c pour clés). CPU uniquement.  OBJECTIF (N6.6f/v14, suite des pièces 1–3 déjà livrées : `reports/rapport-chef-v14-check … [2590 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2870 caractères tronqués]

*64 appels d'outils.* Actions notables :

- bash — Lire les 20 premières lignes des rapports
- bash — Vérifier présence des artefacts et environnements
- bash — Inspecter les clés des npz
- bash — Lire méta du chef et début du texte DUDH
- bash — Lister les fonctions et constantes des outils 2 et 3
- bash — Inspecter les clés du méta chef sans le lire en entier
- bash — Lire début des tests de sérialisation chef
- bash — Lister tests calibration et adaptateur
- bash — Lister API de chef_v14_serialiser
- bash — Lire tokenisation et entrée de calibrer_texte
- bash — Lire chargement articles et mesurer
- bash — Lire l'API du chargeur de lexique
- bash — Lire chargement et inférence des folds du chef
- bash — Lire fin de calibrer_texte et statut L3
- … et 50 autres

**Synthèse produite :**

⏵ 1. Fait — chiffre : proxy bout-en-bout mesuré (chef sous le lexique, non intégré) : couverture 0,8053, inconnu 0,1947, confiance chef 0,2340 vs lexique 0,2193, statut Ł3 31 vrai/11 inconnu/0 faux vs 33/9/0 (2 divergences №) ; 53 paires : corr. centrée 0,0745, MRR 0,1262 (aléatoire 0,0944, identité lexique 1,0 triviale).
2. Fichiers — tools/proxy_v14.py, tools/tests/test_proxy_v14.py, reports/rapport-proxy-v14-chef.md, reports/proxy-v14-chef.json, work/proxy-v14/{predictions-chef-dudh.npz,mesure-copie.json} ; aucun fichier existant modifié.
3. Mesure — python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14 → 3 articles DUDH, 150 états, 5 folds moyennisés, 76 mots de contenu dont 55 connus ; 14 tests verts (pytest 14 passed).
4. Contrôle négatif — poids permutés/aléatoires non triviaux et divergents (écart max 0,546/0,515, MRR 0,091/0,104) ; texte mélangé → couverture 0/inconnu 1/14 inconnu ; sha256 altéré refusé (sha256_altere, CALIB_LEX_SHA256) ; déterminisme identique ; JSON strict.
5. Ce qui pourrait le rendre faux — 3 articles/53 paires/47 mots ; couverture-inconnu partagés avec le lexique ; corr. profil 0,9777 portée par le profil moyen (corr. centrée 0,0745) ; confiance non validée ; moyenne 5 folds = choix ; MRR non comparable au checkpoint.
6. Limites — non testé : rôles/ordre/identité, intégration moteur, golden 3 articles, au-delà des 3 articles DUDH, torch/réentraînement ; texte mélangé sans états natifs précalculés.
7. Prochaine action — accepter la mesure du proxy ou entraîner une tête 384→14 sur paires DUDH pour réduire l'écart de structure par mot.
8. Diff d'état (en-cours) — Proxy v14 pièce 4 mesuré : 3 articles DUDH, 150 états, chef 5 folds, calibration couverture 0,8053, confiance 0,2340 vs lexique 0,2193, statut Ł3 31/11/0 vs 33/9/0, 53 paires corr. centrée 0,0745, MRR 0,1262 vs 0,0944 ; chef sous lexique, non intégré ; 14 tests verts.
9. Commit — aucun (pas de git add, aucun fichier existant modifié).
10. Blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py` | 1 | 11 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-proxy-v14-chef.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lire les 20 premières lignes des rapports
- **T1** Vérifier présence des artefacts et environnements
- **T1** Inspecter les clés des npz
- **T1** Lire méta du chef et début du texte DUDH
- **T1** Lister les fonctions et constantes des outils 2 et 3
- **T1** Inspecter les clés du méta chef sans le lire en entier
- **T1** Lire début des tests de sérialisation chef
- **T1** Lister tests calibration et adaptateur
- **T1** Lister API de chef_v14_serialiser
- **T1** Lire tokenisation et entrée de calibrer_texte
- **T1** Lire chargement articles et mesurer
- **T1** Lire l'API du chargeur de lexique
- **T1** Lire chargement et inférence des folds du chef
- **T1** Lire fin de calibrer_texte et statut L3
- **T1** Lire degres lexique et chargement instrument
- **T1** Inspecter le contenu détaillé des états adaptateur
- **T1** Inspecter le JSON de mesure de l'adaptateur
- **T1** Lire la construction Y_lexique et métriques article
- **T1** Lister les mots couverts par le lexique et leur statut
- **T1** Chercher le traitement lexique dans executer_mesure
- **T1** Lire remplissage Y_lexique et trouver la ligne nulle
- **T1** Voir projection lexicale et stats par article
- **T1** Lire en-tête et chargement lexique adaptateur
- **T1** Lire métriques et prédictions du méta chef
- **T1** Explorer tokens, inférence 5 folds et corrélations lexique
- **T1** Rejouer calibration lexique de référence
- **T1** Calculer calibration chef, écarts et contrôles de poids
- **T1** Chercher graine de texte mélangé à couverture nulle
- **T1** Calculer calibration chef vs lexique et contrôles
- **T1** Évaluer poids permutés, aléatoires, états permutés
- **T1** Pré-calcul statuts paires, confiance, texte mélangé
- **T1** Comparer lignes 1-3 de _fra.txt aux articles JSONL
- **T1** Voir format d'écriture JSON strict existant
- **T1** Vérifier la structure d'agreger_calibration
- **T1** Compiler et exécuter le proxy v14
- **T1** Vérifier la taille et les fonctions du proxy
- **T1** Exécuter le proxy après correction
- **T1** Résumer les résultats JSON du proxy
- **T1** Extraire les chiffres détaillés du JSON
- **T1** Lancer test_proxy_v14.py en mode verbose
- … et 4 autres

## 4. Mesures et résultats marquants

- **T1** `> **Chiffre** : 3 articles DUDH français : **150** mots adaptateur pour **146** tokens décomposeur, **146 appariés, 0 manquant, 4 en trop** (désalignement symétrique **1,351 %**, couverture des lettre`
- **T1** `> **Mesure** : art. 1 34/34 appariés (0 %) · art. 2 99 vs 95, 95 appariés, 4 en trop (2,062 %, lettres 96,85 %) · art. 3 17/17 (0 %) ; couverture caractères 81,18 % / 78,97 % / 76,00 % ; `SEPARATEURS``
- **T1** `POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait`
- **T1** `REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).`
- **T1** `{"schema": "drave.proxy-v14-chef", "statut": "proxy_bout_en_bout_mesure_non_integre", "sous_lexique": true, "integre": false, "json": "reports/proxy-v14-chef.json", "chiffre": "3 articles DUDH, 150 ét`
- **T1** `AssertionError: 'NaN' unexpectedly found in '{\n "schema": "drave.proxy-v14-chef",\n "version": 1,\n "date": "2026-12-18",\n "ligne_roadmap": "N6.6f/v14 pièce 4 — proxy bout-en-bout (états → chef → ca`
- **T1** `..............                                                           [100%]`
- **T1** `> **Verdict (chiffre)** : ✅ **proxy mesuré sur 3 articles DUDH français (150 états × 5 folds moyennisés)** — calibration chef : couverture **0,8053**, inconnu *`
- **T1** `> **Dispositif** : états natifs fins-de-mots `work/adaptateur-v14/etats-fins-mots-dudh.npz` (150×384, sha256 vérifié) → chef `reports/chef-v14-mlp-torch.npz` +`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 17, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", line 411, in calibrer_texte     de
- **T1** : art 1 chef couv 0.9412 inc 0.0588 conf 0.2645 n_deg 16 l3 {'vrai': 10, 'inconnu': 4, 'faux': 0}    lex couv 0.9412 inc 0.0588 conf 0.2451 n_deg 16 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0}    l3 diff {
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", line 821, in <module>     raise SystemExit(main())                      ~~~~^^ 

