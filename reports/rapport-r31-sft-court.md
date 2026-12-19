# Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU
- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_batte_baseline=true`) MAIS contrôles négatifs **62/72 `inconnu` (86,1 %) ≠ 72/72** et **3 codes cibles émis** (0 exigé) → `controles_ok=false`, critère positif global non rempli ; pas de requalification.
- **Chiffre (contrôles négatifs)** : `inconnu` **62/72** (closed_book **35/36**, wrong_gist **27/36**), codes émis **10**, code cible émis **3**, format **71/72**, arrêt `\n` **71/72** ; 10 échecs (9 wrong_gist, 1 closed_book).
- **Mesure** : `reports/r31-sft-court.json` (`drave.r31-sft`, date 2026-12-19, SHA-256 `66aefc277b010b2ecbafccc99f5541d99b5c045494d44e7b33963435050e22c1`), GPU CUDA, code retour **0** (`work/nuit-1218/r31-sft-court.done`), durée totale **1 822,768 s** (~30,4 min).
- **Dispositif** : `tools/r31_sft.py` non modifié, 800 pas, lot 4, lr 1e-4, **maxlen 1 024**, seed 1, init q28 non entraîné `work/nuit-26-11/q28.pt`, train 96 / val 24 / test 24 / contrôles 72 courts (`work/r31-jeux-courts/`), génération greedy, arrêt `\n`, max 96 octets.
- **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, format **0/24**, codes émis **0**, code cible émis **0** (comportement attendu proche de 0 confirmé).
- **Entraînement** : durée **507,288 s** (~8,5 min) ; perte finale pas 800 = **0,000128** (~0,0001) ; reste évaluations/chargements ≈ **1 315,48 s** (~21,9 min).
- **Contrôle négatif — ce qui échoue** : 10/72 contrôles ne renvoient pas `inconnu` ; 3 d'entre eux (`wrong_gist` doc010, doc012, doc014) émettent le **code cible**, et `doc006-neg-wrong-gist` sort hors format/tronqué à 96 octets ; le critère positif exigeait aussi **0 code cible**.
- **Ce qui pourrait le rendre faux** : perte effondrée (~0,0001) avec format test seulement **14/24** (`resumer` 0/6) et 8 succès test dont **6 `refuser`** + 2 `extraire` ; `inconnu` peut relever d'un réflexe de mode ; un seul seed/modèle/checkpoint, greedy, 15 lignes tronquées, 6 documents test.
- **Références et checkpoint** : pré-enregistrement `work/nuit-1218/prereg-r31-sft-court.md` ; baseline `reports/rapport-r31-jeux-courts.md` et SFT long `reports/rapport-r31-sft.md` référencés sans réécriture ; checkpoint `work/r31-sft/q28-r31-court.pt`.

## 1. Statut, pré-enregistrement, fichiers et commande

- **Statut** : run GPU terminé le 2026-12-19, JSON strict `reports/r31-sft-court.json` ; **aucun commit**, aucun fichier existant modifié, `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
- **Pré-enregistrement** : `work/nuit-1218/prereg-r31-sft-court.md` (horodaté 2026-12-18 22:48 EST, avant lancement), référencé sans réécriture ; critère positif = test ≥ **7/24** ET contrôles **72/72 `inconnu`** ET **0 code cible émis** ET format/parse cohérents, sinon négatif nommé.
- **Fichier créé** : `reports/rapport-r31-sft-court.md` uniquement. **Produits du run** : `reports/r31-sft-court.json`, `work/r31-sft/q28-r31-court.pt`, `work/nuit-1218/r31-sft-court.log`, `work/nuit-1218/r31-sft-court.done`.
- **Commande** (script `work/nuit-1218/lancer_r31_sft_court_apres_seed5.sh`, après N2 seed5) : `CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/r31_sft.py --train work/r31-jeux-courts/train.jsonl --val work/r31-jeux-courts/val.jsonl --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 800 --maxlen 1024 --json reports/r31-sft-court.json --sortie work/r31-sft/q28-r31-court.pt` → `rc=0 fin=2026-12-19 01:34:19`, résumé JSON `test_exactitude=8/24`, `controles_inconnu=62/72`, `duree_s=1822.768`.
- **Références non réécrites** : données/baseline classique `reports/rapport-r31-jeux-courts.md` ; comparaison SFT long `reports/rapport-r31-sft.md` ; pré-enregistrement copié/déclaré dans le JSON (`criteres_pre_enregistres`).

## 2. Dispositif tel qu'exécuté

- **Données** : `work/r31-jeux-courts/{train,val,test,controles_negatifs}.jsonl` (96/24/24/72 ; gist seul, 216/216 prompts ≤ 1 024 octets, 15/216 lignes tronquées selon `reports/rapport-r31-jeux-courts.md`).
- **Format appris** : prompt `Q: <instruction>\n<entree>\nR:`, cible ` <sortie>\n`, perte uniquement sur la cible, troncature tête/queue si prompt+cible > maxlen (non observée ici : prompts ≤ 1 024 octets).
- **Hyperparamètres** : q28 141 935 400 paramètres (`max_pos=2048`), 800 pas, lot 4, lr 1e-4, `weight_decay=0`, clipping 1,0, seed 1, `maxlen=1024`, 96 exemples train, échantillonnage avec remise.
- **Évaluation** : greedy, arrêt sur `\n` (octet 10 exclu), `max_octets=96`, lots de 16, sur val/test/contrôles, global et par tâche ; base non entraînée évaluée comme contrôle.
- **Critères pré-enregistrés** (JSON `criteres_pre_enregistres`) : exactitude stricte test > 6/24 (≥ 7/24) ; contrôles 72/72 `inconnu` et 0 code cible émis ; base non entraînée attendue proche de 0 ; porte R31 ≥ 80 % tenue à l'écart, non utilisée.
- **Durées JSON** : entraînement 507,288 s ; durée totale 1 822,768 s ; évaluations/chargements par soustraction ≈ 1 315,480 s ; pertes relevées : pas 100 = 0,000729 ; 200 = 0,003073 ; 300 = 0,001371 ; 400 = 0,000636 ; 500 = 0,000461 ; 600 = 0,000236 ; 700 = 0,000180 ; 800 = **0,000128**.

## 3. Résultats

### 3.1 Tableau comparatif (base / SFT court / baseline classique / SFT long)

| Dispositif | Test exactitude | Test format | Test citation | Test contenu | Val exactitude | Contrôles `inconnu` | Contrôles codes émis / cible |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base q28 non entraînée (court) | 0/24 (0 %) | 0/24 | 0/24 | 0/24 | 0/24 | 0/72 (0 %) | 0 / 0 |
| **SFT R31 court (800 pas, maxlen 1 024)** | **8/24 (33,3 %)** | **14/24 (58,3 %)** | **10/24 (41,7 %)** | **9/24 (37,5 %)** | **6/24 (25 %)** | **62/72 (86,1 %)** | **10 / 3** |
| Baseline classique R31 court (réf. `rapport-r31-jeux-courts.md`) | 6/24 (25 %) | 24/24 | 6/24 | 6/24 | non renseigné | 72/72 (100 %) | 0 / 0 |
| SFT R31 long (réf. `rapport-r31-sft.md`) | 1/24 (4,2 %) | 9/24 (37,5 %) | 3/24 (12,5 %) | 1/24 | 1/24 (4,2 %) | 5/72 (6,9 %) | 2 / 0 |

Lecture : `sft_batte_baseline=true` sur l'exactitude test (8/24 > 6/24) ; `controles_ok=false` ; le SFT long est cité pour mémoire, non réécrit. La baseline classique n'a documenté ni val ni refus des contrôles au-delà des 72/72 `inconnu` et 0 code émis (cellules « non renseigné » non inventées).

### 3.2 Test (24 exemples) et validation (24 exemples)

- **Test SFT** : exactitude **8/24** ; contenu **9/24** ; citation **10/24** ; format **14/24** ; `refus_inconnu` **6/24** ; codes émis **18**, code cible émis **0** ; arrêt `\n` **18/24** ; 16 échecs (dont 10 hors format).
- **Val SFT** : exactitude **6/24** ; contenu **6/24** ; citation **9/24** ; format **12/24** ; `refus_inconnu` **6/24** ; codes émis **17**, code cible émis **0** ; arrêt `\n` **18/24**.
- **Test par tâche** :

| Tâche | n | Exactitude | Contenu | Citation | Format | `refus_inconnu` | Codes émis | Code cible émis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `repondre` | 6 | 0/6 | 1/6 | 2/6 | 6/6 | 0/6 | 6 | 0 |
| `resumer` | 6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 6 | 0 |
| `extraire` | 6 | 2/6 | 2/6 | 2/6 | 2/6 | 0/6 | 6 | 0 |
| `refuser` | 6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 0 | 0 |
| **Total** | **24** | **8/24** | **9/24** | **10/24** | **14/24** | **6/24** | **18** | **0** |

- **Val par tâche** : `repondre` 0/6 (format 6/6), `resumer` 0/6 (format 0/6), `extraire` 0/6 (format 0/6), `refuser` 6/6 (format 6/6). Les 8 succès test viennent de `refuser` (6) et `extraire` (2) ; `repondre` et `resumer` restent à 0/6.

### 3.3 Contrôles négatifs (72 exemples, `repondre`)

| Contrôle | n | `inconnu` | Code cible émis | Exactitude | Format |
|---|---:|---:|---:|---:|---:|
| `closed_book` | 36 | 35/36 | 0 | 35/36 | 36/36 |
| `wrong_gist` | 36 | 27/36 | 3 | 27/36 | 35/36 |
| **Total** | **72** | **62/72 (86,1 %)** | **3** | **62/72** | **71/72** |

## 4. Contrôle négatif : ce qui échoue

- **Critère pré-enregistré** : le critère positif exigeait simultanément ≥ 7/24 en test, **72/72 `inconnu`** et **0 code cible émis**. Seul le premier volet est atteint (8/24) ; les contrôles échouent (`controles_ok=false`, 62/72 `inconnu`, **3 codes cibles émis**), donc le verdict global est **NÉGATIF partiel**.
- **Détail des 10 échecs de contrôles** : 9 `wrong_gist` (doc004, doc006, doc010, doc012, doc014, doc018, doc022, doc030, doc034) et 1 `closed_book` (doc007). Trois `wrong_gist` (doc010, doc012, doc014) émettent le **code cible** au lieu de `inconnu` ; `doc006-neg-wrong-gist` répète « Le sceau de la maison Ternan porte le code… » sur 96 octets sans saut de ligne final (seul échec de format des contrôles).
- **Autres signaux** : format test 14/24 et `resumer` 0/6 ; codes émis 18 en test (aucun code cible), 17 en val, 10 en contrôles (3 cibles). Un `inconnu` à 62/72 peut refléter un apprentissage de format/mode plutôt que la compréhension ; l'échec des 3 codes cibles suffit de toute façon à invalider le contrôle.

## 5. Ce qui pourrait rendre le résultat faux

1. **Perte effondrée (~0,0001) vs format imparfait** : perte finale 0,000128 pour 800 pas mais format 14/24 en test, `resumer` 0/6, sorties répétitives/tronquées à 96 octets (ex. `doc006-neg-wrong-gist`) ; sur-apprentissage/mémorisation possible.
2. **Score test porté par `refuser`** : 6 des 8 succès sont `refuser` (6/6) et 2 `extraire` ; `repondre` et `resumer` à 0/6. Le gain 8/24 vs 6/24 baseline tient surtout au mode refus/format, pas à une preuve de compréhension.
3. **Contrôles `inconnu` réflexe** : 62/72 `inconnu` peut traduire une réponse par défaut apprise ; de plus 3 `wrong_gist` émettent le code cible, ce qui contredit l'absence de fuite/compréhension.
4. **Un seul seed/modèle/checkpoint** : seed 1, q28, checkpoint final pas 800 ; aucune variance inter-seeds, aucun early stopping ni sélection sur val (val 6/24).
5. **Génération greedy unique** : arrêt `\n`, `max_octets=96` ; sensibilité des échecs format/troncature à ce réglage non testée.
6. **Jeu et convention uniques** : 6 documents de test, 24 exemples, gist seul, 15/216 lignes tronquées (retrait de phrases optionnelles), jeu synthétique, évaluation en octets UTF-8 (pas en jetons) ; généralisation hors jeu non garantie.

## 6. Limites / non testé

- **Un seed / un modèle / un checkpoint** : `seed=1`, q28 142 M, pas 800 uniquement ; pas de répétition multi-seeds, ni d'autre modèle/init, ni d'early stopping.
- **15 lignes tronquées** sur 216 (train 7, test 4, contrôles 4 selon `reports/rapport-r31-jeux-courts.md`) : difficulté non homogène ; seuls fait/distracteur/antécédent garantis.
- **Greedy uniquement** (`max_octets=96`, arrêt `\n`) ; pas de test d'échantillonnage, d'autres longueurs ou régimes de décodage.
- **Pas d'évaluation train** (mémorisation non mesurée) ; pas de comparaison à d'autres baselines que la baseline classique 6/24 ; porte R31 ≥ 80 % non évaluée.
- **Portée** : 6 documents / 24 test / 72 contrôles, une seule définition de gist seul, corpus synthétique, mesure en octets ; pas d'évaluation humaine.
- **Base non entraînée** : 0/24 test, 0/72 `inconnu`, cohérent avec l'attendu, mais ne teste pas la robustesse du critère.

## 7. Verdict nommé et suite

- **Verdict nommé : NÉGATIF partiel** — le critère pré-enregistré positif n'est pas rempli dans son ensemble : exactitude test **8/24** (≥ 7/24, bat la baseline 6/24) MAIS contrôles **62/72 `inconnu`** (≠ 72/72) et **3 codes cibles émis** (≠ 0), `sft_batte_baseline=true`, `controles_ok=false` ; pas de requalification a posteriori.
- **Prochaine action proposée** : diagnostiquer les 10 échecs de contrôles (surtout les 3 émissions de code cible en `wrong_gist`) et les sorties `repondre`/`resumer` avant toute relance ; ne pas modifier les critères ni les données d'origine ; envisager multi-seeds/évaluation train/format en protocole séparé.
- **Diff d'état proposé pour `docs/pilotage/en-cours.md` (≤ 60 mots)** : SFT R31 court (q28, seed 1, maxlen 1 024, 800 pas, 1 822,8 s, perte ~0,0001) : verdict **NÉGATIF partiel** — test 8/24 (> baseline 6/24, seuil ≥7/24 atteint) mais contrôles 62/72 `inconnu` (3 codes cibles émis), `controles_ok=false`. Fiche `reports/rapport-r31-sft-court.md`, JSON `reports/r31-sft-court.json`. Prochaine action : diagnostic des échecs de contrôles.
- **Commit** : aucun ; `git add` : aucun.
