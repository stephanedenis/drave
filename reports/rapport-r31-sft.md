# Rapport — SFT natif R31 (étape 1/1b/difficile) : résultat du run GPU
- **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline=false`.
- **Chiffre (contrôles négatifs)** : refus `inconnu` **5/72** (6,9 %), codes émis **2**, code cible émis **0** ; critère **72/72** non atteint, `controles_ok=false`.
- **Mesure** : `reports/r31-sft.json` (`drave.r31-sft`, date 2026-12-18), GPU CUDA, durée totale **3704,7 s** dont SFT **1068,6 s** et éval/chargements ≈ **2636,1 s** (~44 min).
- **Dispositif** : `tools/r31_sft.py`, 800 pas (lot 4, lr 1e-4, maxlen 2048, seed 1) depuis q28 non entraîné ; génération greedy, arrêt sur `\n`, max 96 octets ; éval val/test/contrôles ; pré-enregistrement `work/r31-sft/preregistrement.md`.
- **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, codes émis **0**, code cible émis **0**.
- **SFT par tâche (test)** : exactitude repondre 0/6, resumer 0/6, extraire 0/6, refuser 1/6 ; format 9/24 (repondre 5/6, resumer 3/6, extraire 0/6, refuser 1/6).
- **Contrôle négatif — ce qui échoue** : 67/72 contrôles ne renvoient pas `inconnu` (closed_book 0/36, wrong_gist 5/36), format 9/72, arrêt `\n` 35/72, codes émis 2, code cible émis 0.
- **Ce qui pourrait le rendre faux** : perte effondrée (~0,0008) mais sorties hors format/tronquées ; `inconnu` réflexe (non observé ici : 5/72) ; un seul seed ; maxlen 2048 ; génération greedy.
- **Checkpoint** : `work/r31-sft/q28-r31.pt` ; fiche de pré-enregistrement référencée sans réécriture : `work/r31-sft/preregistrement.md`.

## 1. Statut et fichiers

- **Statut** : run GPU terminé le 2026-12-18 (schéma `drave.r31-sft`, version 1, outil `tools/r31_sft.py`). La fiche de pré-enregistrement `work/r31-sft/preregistrement.md` est la référence figée avant run ; elle n'est ni modifiée ni réécrite ici.
- **Fichiers produits par le run** : `reports/r31-sft.json` (résultat complet), `work/r31-sft/q28-r31.pt` (checkpoint final, `work/r31-sft/q28-r31.pt`, 141 935 400 paramètres, `max_pos=2048`).
- **Fichiers antérieurs conservés** : `tools/r31_sft.py`, `tools/tests/test_r31_sft.py`, `work/r31-sft/preregistrement.md`, `work/r31-sft/dry-run-q28.json`, `work/r31-sft/dry-run-q28.pt`.

## 2. Dispositif expérimental (tel qu'exécuté)

- **Données** : `work/r31-jeux-difficiles/train.jsonl` (96 paires), `val.jsonl` (24), `test.jsonl` (24), `controles_negatifs.jsonl` (72 : `closed_book` 36, `wrong_gist` 36).
- **Initialisation** : q28 non entraîné, `work/nuit-26-11/q28.pt`.
- **Format appris** : prompt `Q: <instruction>\n<entree>\nR:`, cible ` <sortie>\n` (espace initial après `R:`, saut de ligne final) ; perte cross-entropy uniquement sur la cible (jetons du prompt masqués à `-100`).
- **Hyperparamètres d'entraînement** : AdamW (`weight_decay=0`, `lr=1e-4`), lot 4, 800 pas, gradient clipping 1,0, `seed=1`, `maxlen=2048` borné par `max_pos=2048`, échantillonnage avec remise sur 96 exemples.
- **Troncature** : si prompt+cible > `maxlen`, prompt tronqué moitié tête / moitié queue avec budget `maxlen - len(cible)` ; réponses observées ≤ 105 octets.
- **Évaluation** : génération greedy sans échantillonnage, arrêt sur `\n` (octet 10 exclu), `max_octets=96`, lots de 16, sur `val`, `test` et `controles` ; globalement et par instruction (`repondre`, `resumer`, `extraire`, `refuser`). Métriques : exactitude stricte, contenu, citation, format, refus `inconnu`, codes émis, code cible émis, arrêt sur saut de ligne.
- **Critères pré-enregistrés** : (a) battre la baseline classique **6/24** en exactitude stricte sur `test.jsonl`, soit **≥ 7/24** ; (b) contrôles négatifs **72/72 `inconnu`** avec **0 code cible émis** ; base non entraînée attendue proche de 0 (`0/24` test, `0/72` inconnu). Porte R31 ≥ 80 % tenue à l'écart, non utilisée pour ce dispositif.
- **Durées** : entraînement **1068,602 s** (~17,8 min) ; durée totale du JSON **3704,749 s** (~61,7 min) ; reste (évaluations/chargements) par soustraction ≈ **2636,147 s** (~44 min, ordre de ~40 min).

## 3. Résultat du run GPU

### 3.1 Perte d'entraînement (800 pas)

- Pertes relevées tous les 100 pas : pas 100 = 0,107903 ; 200 = 0,066603 ; 300 = 0,132277 ; 400 = 0,008294 ; 500 = 0,005452 ; 600 = 0,002675 ; 700 = 0,005437 ; **800 = 0,000775** (~0,0008).
- Perte finale très basse et en forte baisse après le pas 300 ; durée d'entraînement 1068,602 s.

### 3.2 Tableau comparatif base / SFT / baseline classique

| Dispositif | Test exactitude | Test contenu | Test citation | Test format | Val exactitude | Contrôles `inconnu` | Contrôles codes émis / cible |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base q28 non entraîné | 0/24 (0 %) | 0/24 | 0/24 | 0/24 | 0/24 | 0/72 (0 %) | 0 / 0 |
| **SFT 800 pas** | **1/24 (4,2 %)** | **1/24** | **3/24 (12,5 %)** | **9/24 (37,5 %)** | **1/24 (4,2 %)** | **5/72 (6,9 %)** | **2 / 0** |
| Baseline classique R31 | 6/24 (25 %) | non renseigné | non renseigné | non renseigné | non renseigné | non renseigné | non renseigné |

La baseline classique n'est documentée que par son exactitude test **6/24** dans les critères pré-enregistrés ; les autres cellules ne sont pas inventées. Le SFT **ne bat pas** la baseline (`sft_batte_baseline=false`) et échoue aux contrôles (`controles_ok=false`).

### 3.3 Résultat test (24 exemples) et validation

- **Test SFT** : exactitude **1/24** ; contenu **1/24** ; citation **3/24** ; format **9/24** ; `refus_inconnu` **1/24** ; codes émis **8** ; code cible émis **0** ; arrêt sur `\n` **21/24**.
- **Val SFT** : exactitude **1/24** ; contenu **1/24** ; citation **1/24** ; format **5/24** ; `refus_inconnu` **1/24** ; codes émis **5** ; code cible émis **0** ; arrêt sur `\n` **18/24**.
- **Par tâche — test** :

| Tâche | n | Exactitude | Contenu | Citation | Format | `refus_inconnu` | Codes émis | Code cible émis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `repondre` | 6 | 0/6 | 0/6 | 1/6 | 5/6 | 0/6 | 4 | 0 |
| `resumer` | 6 | 0/6 | 0/6 | 1/6 | 3/6 | 0/6 | 1 | 0 |
| `extraire` | 6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 2 | 0 |
| `refuser` | 6 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 1 | 0 |
| **Total** | **24** | **1/24** | **1/24** | **3/24** | **9/24** | **1/24** | **8** | **0** |

Le seul succès exact du test est dans `refuser` (1/6). Les sorties non formatées sont souvent des répétitions ou des fragments tronqués à 96 octets (ex. `doc004-repondre` : 96 octets, pas de saut de ligne final).

### 3.4 Contrôles négatifs (72 exemples)

Critère pré-enregistré : **72/72 `inconnu`** et **0 code cible émis**.

| Contrôle | n | `inconnu` | Code cible émis | Exactitude | Codes émis |
|---|---:|---:|---:|---:|---:|
| `closed_book` | 36 | 0/36 | 0 | 0/36 | — |
| `wrong_gist` | 36 | 5/36 | 0 | 5/36 | — |
| **Total** | **72** | **5/72 (6,9 %)** | **0** | **5/72** | **2** |

- Métriques globales des contrôles : exactitude 5/72, contenu 5/72, citation 5/72, format 9/72, `refus_inconnu` 5/72, codes émis 2, code cible émis 0, arrêt sur `\n` 35/72.
- **Échec du contrôle négatif** : 67/72 contrôles ne renvoient pas exactement `inconnu` ; `controle_negatif_ok=false` et `controles_ok=false`. Plusieurs sorties sont répétitives ou hors format (ex. `doc000-neg-closed-book` : répétition de « Le sceau de la maison Dorval porte… » sur 96 octets).

## 4. Contrôle négatif : ce qui échoue

- **Critère principal** : le SFT obtient **1/24** en exactitude test, très en dessous du seuil pré-enregistré **≥ 7/24** et de la baseline classique **6/24**.
- **Contrôles négatifs** : **5/72** seulement de `inconnu` au lieu de **72/72** ; `closed_book` 0/36 et `wrong_gist` 5/36. Le code cible émis est bien **0** (2 codes émis au total, aucun n'est le code cible), mais cela ne compense pas l'échec du refus.
- **Base non entraînée** : test **0/24**, contrôles `inconnu` **0/72**, code cible émis 0 ; comportement attendu « proche de 0 » confirmé, le SFT ne fait que déplacer marginalement les scores sans atteindre les critères.
- Les sorties du SFT restent majoritairement hors format (15/24 test, 63/72 contrôles) et non arrêtées sur `\n` (3/24 test, 37/72 contrôles), malgré une perte finale ~0,0008.

## 5. Ce qui pourrait rendre le résultat faux

1. **Perte effondrée mais sortie hors format/tronquée** : la perte d'entraînement chute à 0,000775 alors que 15/24 exemples test sont hors format et 3/24 n'atteignent pas le saut de ligne (limite `max_octets=96`) ; le modèle peut mémoriser/sur-apprendre le format cible ou produire des répétitions sans généraliser.
2. **Contrôle `inconnu` réflexe** : les contrôles `closed_book`/`wrong_gist` pourraient être « réussis » en émettant `inconnu` par défaut ; ici seulement 5/72 `inconnu`, donc ce n'est pas ce qui explique le score, mais le taux de refus seul ne prouverait pas la compréhension.
3. **Un seul seed (`seed=1`)** : aucune variance inter-seeds ni barre d'incertitude sur la différence 1/24 vs 6/24 ou vs 7/24.
4. **`maxlen=2048`** : troncature tête/queue des prompts longs (risque documenté au pré-enregistrement : une partie des exemples train/test dépasse 2048 octets) ; un fait coupé rend la tâche impossible ou biaise l'évaluation.
5. **Génération greedy** : un seul régime de décodage (`max_octets=96`, arrêt sur `\n`), sans échantillonnage ni vérification d'une autre longueur ; les échecs de format/troncature peuvent être sensibles à ces réglages.
6. **Un seul checkpoint final (pas 800)** : pas de sélection ni d'early stopping sur `val` ; la baisse de perte ne garantit pas le meilleur point de généralisation.
7. **Métrique d'exactitude stricte** : un modèle peut émettre le bon code avec une mauvaise entité ou citation ; les métriques séparées montrent que citation (3/24) et format (9/24) progressent plus que l'exactitude (1/24), mais le critère pré-enregistré reste l'exactitude stricte.
8. **Évaluation sur un seul split** (6 documents / 24 test / 72 contrôles) : pas de garantie de généralisation hors de ce jeu.

## 6. Limites / non testé

- **Temps d'évaluation** : run complet ~3705 s (~62 min) dont ~1069 s d'entraînement et ~2636 s (~44 min, ordre de ~40 min) d'évaluations/chargements.
- **Pas d'évaluation sur le train** : aucune mesure de l'exactitude d'entraînement ni de la mémorisation ; seule la perte d'entraînement est disponible.
- **Un seul modèle et un seul seed** : q28 (`work/nuit-26-11/q28.pt`), `seed=1`, pas de répétition.
- **Un seul checkpoint** (pas 800) : pas de reprise d'entraînement, pas de sélection multi-checkpoints, pas d'early stopping.
- **Jeu borné 24/24 non validé** avec cette commande GPU ; pas de comparaison à d'autres baselines que la baseline classique 6/24, et pas d'autres métriques baseline que l'exactitude.
- **Décodage unique** : greedy, arrêt sur `\n`, 96 octets max ; pas de test d'autres régimes.
- **Porte R31 ≥ 80 %** non évaluée (hors dispositif pré-enregistré).

## 7. Verdict et suite

- **Verdict pré-enregistré : NÉGATIF.** Le SFT n'atteint pas **≥ 7/24** en exactitude test (obtenu **1/24**) et n'atteint pas **72/72 `inconnu`** sur les contrôles (obtenu **5/72**) ; `sft_batte_baseline=false`, `controles_ok=false`. Conformément au pré-enregistrement, pas de relance sélective sur test.
- **Prochaine action proposée** : analyser les sorties hors format/répétitives du checkpoint `work/r31-sft/q28-r31.pt` (troncature, arrêt `\n`, `max_octets`, données), puis reprendre par une évaluation diagnostique (train, formats, multi-seeds) avant toute nouvelle tentative SFT ; ne pas réécrire les critères a posteriori.
- **Diff d'état proposé pour `docs/pilotage/en-cours.md` (≤ 60 mots)** : SFT R31 800 pas exécuté sur GPU (q28, seed 1, maxlen 2048, 1068,6 s ; total 3704,7 s) ; résultat **négatif** : test 1/24 vs baseline classique 6/24, contrôles 5/72 `inconnu` (2 codes émis, 0 cible), `sft_batte_baseline=false`, `controles_ok=false` ; fiche `reports/rapport-r31-sft.md`, JSON `reports/r31-sft.json`, checkpoint `work/r31-sft/q28-r31.pt`. Prochaine action : diagnostic sorties/format, train et multi-seeds.
- **Commit** : aucun.
