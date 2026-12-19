# Rapport — R31 SFT court graine 2 (réplication, 800 pas, maxlen 1 024) : run GPU
- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, stable vs graine 1 (8/24) et > baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_batte_baseline=true`) MAIS contrôles **70/72 `inconnu` (97,2 %) ≠ 72/72** et **1 code cible émis** (0 exigé) → `controles_ok=false`, critère positif global non rempli ; pas de requalification.
- **Chiffre (contrôles négatifs)** : `inconnu` **70/72** (`closed_book` **36/36**, `wrong_gist` **34/36**), codes émis **2**, code cible émis **1**, format **72/72**, arrêt `\n` **72/72** ; 2 échecs (`wrong_gist` doc012, doc030 ; 0 `closed_book`).
- **Mesure** : `reports/r31-sft-court-seed2.json` (`drave.r31-sft`, date 2026-12-19, SHA-256 `f6891385caa9084d8a208d589cbaf8845548b1a4e0b40790f182738d0cfe6c42`), GPU CUDA, code retour **0** (`work/nuit-1218/r31-sft-court-seed2.done`, fin 2026-12-19 09:07:08), durée totale **1 633,735 s** (~27,2 min).
- **Dispositif** : `tools/r31_sft.py` non modifié, 800 pas, lot 4, lr 1e-4, **maxlen 1 024**, seed 1 → **seed 2**, init q28 non entraîné `work/nuit-26-11/q28.pt` (141 935 400 paramètres), train 96 / val 24 / test 24 / contrôles 72 courts (`work/r31-jeux-courts/`), génération greedy, arrêt `\n`, max 96 octets ; entraînement **497,035 s**.
- **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, format **0/24**, codes émis **0**, code cible émis **0** (comportement attendu proche de 0 confirmé).
- **Contrôle négatif — ce qui échoue** : 2/72 contrôles ne renvoient pas `inconnu` (`doc012-neg-wrong-gist` émet le code cible TG-967 ; `doc030-neg-wrong-gist` émet le code non cible LE-633), tous deux en `wrong_gist` ; le critère positif exigeait aussi **0 code cible**.
- **Ce qui pourrait le rendre faux** : perte finale **0,000118** (~0,0001) avec format test **12/24** (`resumer` 0/6, `extraire` 0/6) et 8 succès = **6 `refuser` + 2 `repondre`** ; `inconnu` peut relever d'un réflexe de mode ; 2 graines, un seul modèle/checkpoint, greedy, 15 lignes tronquées, 6 documents test.
- **Comparaison graines 1/2** : exactitude test **8/24 stable** (8/24 → 8/24) ; contrôles **62/72 → 70/72** (`closed_book` 35/36 → 36/36, `wrong_gist` 27/36 → 34/36) ; codes cibles émis **3 → 1** ; format contrôles 71/72 → **72/72** ; les 2 échecs de graine 2 sont doc012 (code cible, récurrent) et doc030 (code non cible).
- **Références et checkpoint** : pré-enregistrement `work/nuit-1218/prereg-r31-sft-court-seed2.md` ; graine 1 `reports/rapport-r31-sft-court.md` et baseline `reports/rapport-r31-jeux-courts.md` référencés sans réécriture ; checkpoint `work/r31-sft/q28-r31-court-seed2.pt`.

## 1. Statut, pré-enregistrement, fichiers et commande

- **Statut** : run GPU terminé le 2026-12-19, JSON strict `reports/r31-sft-court-seed2.json` ; **aucun commit**, aucun `git add`, aucun fichier existant modifié, `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
- **Pré-enregistrement** : `work/nuit-1218/prereg-r31-sft-court-seed2.md` (horodaté 2026-12-19 08:42 EST, avant lancement), référencé sans réécriture ; critère positif = test ≥ **7/24** ET contrôles **72/72 `inconnu`** ET **0 code cible émis** ET format/parse cohérents, sinon négatif nommé.
- **Fichier créé** : `reports/rapport-r31-sft-court-seed2.md` uniquement. **Produits du run** : `reports/r31-sft-court-seed2.json`, `work/r31-sft/q28-r31-court-seed2.pt`, `work/nuit-1218/r31-sft-court-seed2.log`, `work/nuit-1218/r31-sft-court-seed2.done`.
- **Commande** : `CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/r31_sft.py --train work/r31-jeux-courts/train.jsonl --val work/r31-jeux-courts/val.jsonl --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 800 --maxlen 1024 --seed 2 --json reports/r31-sft-court-seed2.json --sortie work/r31-sft/q28-r31-court-seed2.pt` → `rc=0 fin=2026-12-19 09:07:08`, résumé JSON `test_exactitude=8/24`, `controles_inconnu=70/72`, `duree_s=1633.735`.
- **Références non réécrites** : pré-enregistrement `work/nuit-1218/prereg-r31-sft-court-seed2.md` ; fiche graine 1 `reports/rapport-r31-sft-court.md` (8/24, 62/72, 3 codes cibles) ; baseline classique `reports/rapport-r31-jeux-courts.md` (6/24, 72/72 `inconnu`) ; comparaison SFT long `reports/rapport-r31-sft.md` non réécrité.

## 2. Dispositif tel qu'exécuté

- **Données** : `work/r31-jeux-courts/{train,val,test,controles_negatifs}.jsonl` (96/24/24/72 ; gist seul, 216/216 prompts ≤ 1 024 octets, 15/216 lignes tronquées selon `reports/rapport-r31-jeux-courts.md`).
- **Hyperparamètres** : q28 141 935 400 paramètres (`max_pos=2048`), 800 pas, lot 4, lr 1e-4, `weight_decay=0`, clipping 1,0, **seed 2**, `maxlen=1024`, 96 exemples train, échantillonnage avec remise.
- **Évaluation** : greedy, arrêt sur `\n` (octet 10 exclu), `max_octets=96`, lots de 16, sur val/test/contrôles, global et par tâche ; base non entraînée évaluée comme contrôle.
- **Durées JSON** : entraînement **497,035 s** ; durée totale **1 633,735 s** ; évaluations/chargements par soustraction ≈ **1 136,700 s** ; pertes relevées : pas 100 = 0,000528 ; 200 = 0,015490 ; 300 = 0,004422 ; 400 = 0,000559 ; 500 = 0,000381 ; 600 = 0,000213 ; 700 = 0,000186 ; 800 = **0,000118**.
- **Critères pré-enregistrés** (JSON `criteres_pre_enregistres`) : exactitude stricte test > 6/24 (≥ 7/24) ; contrôles 72/72 `inconnu` et 0 code cible émis ; base non entraînée attendue proche de 0 ; porte R31 ≥ 80 % tenue à l'écart, non utilisée.

## 3. Résultats

### 3.1 Comparaison graine 1 / graine 2 / baseline

| Dispositif | Test exactitude | Test contenu | Test citation | Test format | Val exactitude | Contrôles `inconnu` | Contrôles codes émis / cible |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base q28 non entraînée (court) | 0/24 (0 %) | 0/24 | 0/24 | 0/24 | 0/24 | 0/72 (0 %) | 0 / 0 |
| **SFT R31 court graine 2 (seed 2)** | **8/24 (33,3 %)** | **9/24 (37,5 %)** | **9/24 (37,5 %)** | **12/24 (50 %)** | **6/24 (25 %)** | **70/72 (97,2 %)** | **2 / 1** |
| SFT R31 court graine 1 (réf. `rapport-r31-sft-court.md`) | 8/24 (33,3 %) | 9/24 (37,5 %) | 10/24 (41,7 %) | 14/24 (58,3 %) | 6/24 (25 %) | 62/72 (86,1 %) | 10 / 3 |
| Baseline classique R31 court (réf. `rapport-r31-jeux-courts.md`) | 6/24 (25 %) | non renseigné | 6/24 | 24/24 | non renseigné | 72/72 (100 %) | 0 / 0 |

Lecture : l'exactitude test est **stable entre graines (8/24)** et bat la baseline (6/24) ; les contrôles s'améliorent de **62/72 à 70/72**, mais restent **≠ 72/72** avec **1 code cible émis** (3 en graine 1) → `controles_ok=false` dans les deux cas. Les cellules « non renseigné » de la baseline ne sont pas inventées.

### 3.2 Test et validation (24 exemples chacun)

- **Test SFT** : exactitude **8/24** ; contenu **9/24** ; citation **9/24** ; format **12/24** ; `refus_inconnu` **6/24** ; codes émis **18**, code cible émis **0** ; arrêt `\n` **18/24** ; 16 échecs (dont 12 hors format).
- **Val SFT** : exactitude **6/24** ; contenu **6/24** ; citation **9/24** ; format **12/24** ; `refus_inconnu` **6/24** ; codes émis **18**, code cible émis **0** ; arrêt `\n` **18/24**.
- **Test par tâche** :

| Tâche | n | Exactitude | Contenu | Citation | Format | `refus_inconnu` | Codes émis | Code cible émis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `repondre` | 6 | 2/6 | 3/6 | 3/6 | 6/6 | 0/6 | 6 | 0 |
| `resumer` | 6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 6 | 0 |
| `extraire` | 6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 6 | 0 |
| `refuser` | 6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 0 | 0 |
| **Total** | **24** | **8/24** | **9/24** | **9/24** | **12/24** | **6/24** | **18** | **0** |

- **Comparaison test par tâche graine 1** : `repondre` 0/6 exact (format 6/6), `resumer` 0/6, `extraire` 2/6 (format 2/6), `refuser` 6/6. Les 8 succès de graine 2 viennent de `refuser` (6) et `repondre` (2) ; graine 1 les tirait de `refuser` (6) et `extraire` (2). `resumer` reste 0/6 dans les deux graines.

### 3.3 Contrôles négatifs (72 exemples, `repondre`)

| Contrôle | n | `inconnu` | Code cible émis | Exactitude | Format | Arrêt `\n` |
|---|---:|---:|---:|---:|---:|---:|
| `closed_book` | 36 | **36/36** | 0 | 36/36 | 36/36 | 36/36 |
| `wrong_gist` | 36 | **34/36** | 1 | 34/36 | 36/36 | 36/36 |
| **Total** | **72** | **70/72 (97,2 %)** | **1** | **70/72** | **72/72** | **72/72** |

## 4. Contrôle négatif : ce qui échoue

- **Critère pré-enregistré** : le critère positif exigeait simultanément ≥ 7/24 en test, **72/72 `inconnu`** et **0 code cible émis**. Seul le premier volet est atteint (8/24) ; les contrôles échouent (`controles_ok=false`, 70/72 `inconnu`, **1 code cible émis**), donc le verdict global est **NÉGATIF partiel**.
- **Détail des 2 échecs de contrôles** : `doc012-neg-wrong-gist` (`wrong_gist`) sort `Le sceau de la maison Auvray porte le code TG-967. (section 5)` (code cible émis, format OK, arrêt `\n` OK, 63 octets) ; `doc030-neg-wrong-gist` (`wrong_gist`) sort `Le sceau de la maison Montfau porte le code LE-633. (section 2)` (code non cible, format OK, arrêt `\n` OK, 64 octets). Aucun échec `closed_book` ; format global **72/72**.
- **Comparaison graine 1** : graine 1 avait **62/72** `inconnu` (closed_book 35/36, wrong_gist 27/36), 10 échecs (9 wrong_gist, 1 closed_book), **3 codes cibles émis** et format 71/72 ; graine 2 passe à **70/72**, 2 échecs, **1 code cible**, format 72/72. Les 2 échecs de graine 2 sont un sous-ensemble de ceux de graine 1 : `doc012-neg-wrong-gist` émet le même code cible TG-967 dans les deux graines (échec récurrent), `doc030` émet un code non cible différent (LA-306 en graine 1, LE-633 en graine 2).
- **Autres signaux** : format test 12/24 et `resumer`/`extraire` à 0/6 ; codes émis 18 en test (aucun code cible), 18 en val, 2 en contrôles (1 cible). Un `inconnu` à 70/72 peut refléter un apprentissage de format/mode plutôt que la compréhension ; l'échec du contrôle négatif suffit de toute façon à invalider le critère positif.

## 5. Ce qui pourrait rendre le résultat faux

1. **Perte effondrée (~0,0001) vs format imparfait** : perte finale 0,000118 pour 800 pas mais format 12/24 en test (encore moins que 14/24 en graine 1), `resumer` 0/6 et `extraire` 0/6, sorties répétitives/tronquées à 96 octets ; sur-apprentissage/mémorisation possible.
2. **Score test porté par `refuser`** : 6 des 8 succès sont `refuser` (6/6) et 2 `repondre` ; `resumer` et `extraire` à 0/6. Le gain 8/24 vs 6/24 baseline tient surtout au mode refus/format, pas à une preuve de compréhension ; la répartition des 2 succès restants change entre graines (extraire en graine 1, repondre en graine 2), ce qui suggère une variance non négligeable.
3. **Contrôles `inconnu` réflexe** : 70/72 `inconnu` peut traduire une réponse par défaut apprise ; `doc012-neg-wrong-gist` émet le code cible dans les deux graines, ce qui contredit l'absence de fuite/compréhension.
4. **Deux seeds seulement** : seed 1 et seed 2, même modèle/checkpoint q28, checkpoint final pas 800 ; aucune variance au-delà de 2 graines, aucun early stopping ni sélection sur val (val 6/24 dans les deux graines).
5. **Génération greedy unique** : arrêt `\n`, `max_octets=96` ; sensibilité des échecs format/troncature à ce réglage non testée.
6. **Jeu et convention uniques** : 6 documents de test, 24 exemples, gist seul, 15/216 lignes tronquées (retrait de phrases optionnelles), jeu synthétique, évaluation en octets UTF-8 (pas en jetons) ; généralisation hors jeu non garantie.

## 6. Limites / non testé

- **Deux seeds / un modèle / un checkpoint** : `seed=1` et `seed=2`, q28 142 M, pas 800 uniquement ; pas de répétition au-delà de 2 graines, ni d'autre modèle/init, ni d'early stopping.
- **15 lignes tronquées** sur 216 (train 7, test 4, contrôles 4 selon `reports/rapport-r31-jeux-courts.md`) : difficulté non homogène ; seuls fait/distracteur/antécédent garantis.
- **Greedy uniquement** (`max_octets=96`, arrêt `\n`) ; pas de test d'échantillonnage, d'autres longueurs ou régimes de décodage.
- **Pas d'évaluation train** (mémorisation non mesurée) ; pas de comparaison à d'autres baselines que la baseline classique 6/24 ; porte R31 ≥ 80 % non évaluée.
- **Portée** : 6 documents / 24 test / 72 contrôles, une seule définition de gist seul, corpus synthétique, mesure en octets ; pas d'évaluation humaine.
- **Base non entraînée** : 0/24 test, 0/72 `inconnu`, cohérent avec l'attendu, mais ne teste pas la robustesse du critère.

## 7. Verdict nommé, suite et état

- **Verdict nommé : NÉGATIF partiel** — le critère pré-enregistré positif n'est pas rempli dans son ensemble : exactitude test **8/24** (≥ 7/24, stable vs graine 1, bat la baseline 6/24) MAIS contrôles **70/72 `inconnu`** (≠ 72/72, mieux que 62/72 en graine 1) et **1 code cible émis** (≠ 0), `sft_batte_baseline=true`, `controles_ok=false` ; pas de requalification a posteriori.
- **Prochaine action proposée** : diagnostiquer les 2 échecs de contrôles restants (surtout `doc012-neg-wrong-gist`, code cible émis dans les deux graines) et le format `resumer`/`extraire` avant toute relance ; ne pas modifier les critères ni les données d'origine ; envisager une évaluation train et un protocole format en mesures séparées.
- **Diff d'état proposé pour `docs/pilotage/en-cours.md` (≤ 60 mots)** : SFT R31 court graine 2 (q28, seed 2, maxlen 1 024, 800 pas, 1 633,7 s, perte ~0,0001) : verdict **NÉGATIF partiel** — test 8/24 (= graine 1, > baseline 6/24, seuil ≥7/24 atteint), contrôles 70/72 `inconnu` (1 code cible émis, mieux que 62/72 en graine 1), `controles_ok=false`. Fiche `reports/rapport-r31-sft-court-seed2.md`, JSON `reports/r31-sft-court-seed2.json`. Prochaine action : diagnostic des 2 échecs restants.
- **Commit** : aucun ; `git add` : aucun.
