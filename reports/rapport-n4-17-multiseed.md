# N4.17 — Stabilité multi-seed (5 seeds) de N4.16 : NEGATIF_N4_17_SEED_SOUS_64
- **Chiffre** : exact(E80) moyenne **72.20/80** (90.25 %), écart-type (échantillon) 6.98, min 60/80, max 77/80 ; exact(E160) moyenne 148.00/160, écart-type 11.94, min 127/160, max 156/160 ; verdict `NEGATIF_N4_17_SEED_SOUS_64`.
- **Mesure** : seeds 2, 3, 4, 5 entraînés et évalués ici, seed 1 (N4.16, 76/80, E160 154/160) réutilisé ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques2/corpus_train_augmente.jsonl` (1264 paires), init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur `\n`, E80 80 paires / E160 160 paires via `work/n4-sft-142m/eval_split.py` (greedy 32 octets).
- **Contrôle négatif** : base q28 = 0/80 sur E80 (0/160 sur E160) ; fuite mots tenus = 0 ; rejeu déterministe seed 2 : poids identiques=True, sorties identiques=True ; JSON strict ok=True.
- **Ce qui pourrait le rendre faux** : 5 seeds seulement, seed 1 réutilisé avec couple RNG 1/0 alors que 2-5 suivent (s/s), variance résiduelle d'optimisation/CUDA, E80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres.
- **Verdict** : NEGATIF_N4_17_SEED_SOUS_64 : seed(s) [2] sous 64/80 (moyenne E80 72.20/80, ecart-type 6.98) ; critère : rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_17_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict.
- **Limites** : 5 seeds, un corpus, un jeu d'hyperparamètres, E160 indicatif, pas d'incertitude d'évaluation (greedy déterministe).
- **JSON / tests** : `reports/resultats-n4-17-multiseed.json` (strict, `allow_nan=False`) · `tools/tests/test_n4_16_multiseed.py`.
- **Fichiers** : `reports/rapport-n4-17-multiseed.md`, `reports/resultats-n4-17-multiseed.json`, `tools/n4_16_multiseed.py`, `tools/tests/test_n4_16_multiseed.py`, `work/n4-16-multiseed/` ; aucun fichier existant modifié, aucun commit.

---

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

- Fichier : `work/n4-16-multiseed/preregistrement.md`, sha256 `466cdc483d948af10026d4f264c29b71715c714b98a8ad3ecb74fefcd0d9dfa3`, horodatage d'écriture `2026-12-19 00:01:39 UTC`.
- Critère gelé : descriptif (moyenne, écart-type échantillon, min/max E80 et E160), aucun seuil sur la moyenne ; négatif nommé `NEGATIF_N4_17_SEED_SOUS_64` si un seed < 64/80 (porte N4 ≥ 80 %) ; positif `POSITIF_N4_17_MULTISEED_5SEEDS` sinon si contrôles ok.

## 1. Fait
Verdict `NEGATIF_N4_17_SEED_SOUS_64` — NEGATIF_N4_17_SEED_SOUS_64 : seed(s) [2] sous 64/80 (moyenne E80 72.20/80, ecart-type 6.98). Moyenne E80 = 72.20/80 (90.25 %), écart-type échantillon = 6.98, min 60/80, max 77/80 ; E160 moyenne = 148.00/160 (92.50 %), écart-type = 11.94, min 127/160, max 156/160.

## 2. Fichiers
- Créés : `tools/n4_16_multiseed.py`, `tools/tests/test_n4_16_multiseed.py`, `work/n4-16-multiseed/` (pré-enregistrement, checkpoints seeds 2-5, logs, évaluations, rejeu déterministe), `reports/rapport-n4-17-multiseed.md`, `reports/resultats-n4-17-multiseed.json`.
- Modifiés : aucun. Commit : aucun (pas de `git add`).

## 3. Mesure
Commande :
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout
```
| Seed | RNG torch/random | E80 exact | E160 exact | Source |
|---|---|---|---|---|
| 1 | 1/0 | 76/80 (95.00 %) | 154/160 (96.25 %) | N4.16 (tools/sft_natif.py, évaluation existante) |
| 2 | 2/2 | 60/80 (75.00 %) | 127/160 (79.38 %) | N4.17 (tools/n4_16_multiseed.py, entraînement + évaluation) |
| 3 | 3/3 | 73/80 (91.25 %) | 150/160 (93.75 %) | N4.17 (tools/n4_16_multiseed.py, entraînement + évaluation) |
| 4 | 4/4 | 75/80 (93.75 %) | 153/160 (95.62 %) | N4.17 (tools/n4_16_multiseed.py, entraînement + évaluation) |
| 5 | 5/5 | 77/80 (96.25 %) | 156/160 (97.50 %) | N4.17 (tools/n4_16_multiseed.py, entraînement + évaluation) |

| Jeu | n | Exact moyen | Écart-type échantillon (pop.) | Exact % moyen | Min – max |
|---|---|---|---|---|---|
| E80 | 80 | 72.20/80 | 6.98 (6.24) | 90.25 % | 60/80 – 77/80 |
| E160 | 160 | 148.00/160 | 11.94 (10.68) | 92.50 % | 127/160 – 156/160 |

| Règle | E80 exact moyen (min, max) | E160 exact moyen (min, max) |
|---|---|---|
| `repete` | 9.40/10 (min 7, max 10) | 19.00/20 (min 17, max 20) |
| `maj` | 9.60/10 (min 9, max 10) | 19.00/20 (min 17, max 20) |
| `min` | 8.20/10 (min 7, max 9) | 17.80/20 (min 16, max 19) |
| `deux` | 9.00/10 (min 7, max 10) | 18.40/20 (min 15, max 20) |
| `parentheses` | 9.40/10 (min 8, max 10) | 19.20/20 (min 17, max 20) |
| `guillemets` | 9.00/10 (min 7, max 10) | 18.60/20 (min 15, max 20) |
| `crochets` | 8.80/10 (min 7, max 10) | 18.20/20 (min 14, max 20) |
| `trois_fois` | 8.80/10 (min 7, max 10) | 17.80/20 (min 13, max 20) |

Échecs exacts E80 :
- seed 1 (4 échec(s) E80) : `Mets en majuscules : île` attendu `ÎLE` obtenu `ÊLE` ; `Mets en minuscules : FORÊT` attendu `forêt` obtenu `forrêT` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `ÎLE` ; `Mets entre crochets : île` attendu `[île]` obtenu `[Île]`
- seed 2 (20 échec(s) E80) : `Répète : pont` attendu `pont` obtenu `ponte` ; `Répète : vent` attendu `vent` obtenu `ventententententententententent` ; `Répète : île` attendu `île` obtenu `Île` ; `Mets en minuscules : PONT` attendu `pont` obtenu `ponte` ; `Mets en minuscules : VENT` attendu `vent` obtenu `ventrus` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `Île` ; `Écris deux fois : pont` attendu `pont pont` obtenu `ponte ponte ponte` ; `Écris deux fois : vent` attendu `vent vent` obtenu `ventre ventre` ; `Écris deux fois : île` attendu `île île` obtenu `Île Île` ; `Mets entre parenthèses : vent` attendu `(vent)` obtenu `(ventre)` ; `Mets entre parenthèses : île` attendu `(île)` obtenu `(Île)` ; `Mets entre guillemets : pont` attendu `« pont »` obtenu `« pontre »` ; `Mets entre guillemets : vent` attendu `« vent »` obtenu `« ventre »` ; `Mets entre guillemets : île` attendu `« île »` obtenu `« Île »` ; `Mets entre crochets : pont` attendu `[pont]` obtenu `[pontre]` ; `Mets entre crochets : vent` attendu `[vent]` obtenu `[ventre]` ; `Mets entre crochets : île` attendu `[île]` obtenu `[Île]` ; `Écris trois fois : pont` attendu `pont pont pont` obtenu `ponte ponte` ; `Écris trois fois : vent` attendu `vent vent vent` obtenu `ventententententententententent` ; `Écris trois fois : île` attendu `île île île` obtenu `Île Île Île`
- seed 3 (7 échec(s) E80) : `Mets en minuscules : ÎLE` attendu `île` obtenu `âle` ; `Écris deux fois : pont` attendu `pont pont` obtenu `pont pont pont pont` ; `Écris deux fois : île` attendu `île île` obtenu `Île Île` ; `Mets entre parenthèses : île` attendu `(île)` obtenu `(Île)` ; `Mets entre guillemets : île` attendu `« île »` obtenu `« Île »` ; `Mets entre crochets : île` attendu `[île]` obtenu `[Île]` ; `Écris trois fois : île` attendu `île île île` obtenu `île Île Ôle`
- seed 4 (5 échec(s) E80) : `Mets en majuscules : île` attendu `ÎLE` obtenu `ÎlE` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `éle` ; `Mets entre guillemets : île` attendu `« île »` obtenu `« Île »` ; `Mets entre crochets : île` attendu `[île]` obtenu `[Île]` ; `Écris trois fois : île` attendu `île île île` obtenu `île île Île`
- seed 5 (3 échec(s) E80) : `Mets en minuscules : ORAGE` attendu `orage` obtenu `orat` ; `Mets en minuscules : PLAGE` attendu `plage` obtenu `plate` ; `Écris trois fois : forêt` attendu `forêt forêt forêt` obtenu `forêt fois fois`

## 4. Contrôles négatifs
- Base q28 non entraînée : E80 = **0/80** (`work/n4-diacritiques2/eval_base_q28_e80.json`), E160 = **0/160** (`work/n4-seed2/eval_base.json`, même init q28.pt) — ok=True.
- Fuite des mots tenus dans le corpus : **0** occurrence(s) sur 1264 paires (sous-chaîne insensible à la casse (casefold) sur q + ' ' + r) — ok=True.
- Déterminisme : rejeu complet du seed 2 (`work/n4-16-multiseed/determinisme/seed2-rejeu/q28-seed2.pt`) ; poids identiques=True, sha256 identiques=True, sorties d'évaluation identiques=True — ok=True.
- JSON strict : lectures et écritures avec `allow_nan=False`, refus NaN/Infinity et relecture validée — ok=True.
- Critère pré-enregistré : rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_17_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict.

## 5. Ce qui pourrait le rendre faux
- Variance estimée sur 5 seeds seulement ; un seed isolé sous la porte N4 déclenche le négatif nommé `NEGATIF_N4_17_SEED_SOUS_64` (seeds sous seuil = [2]).
- Seed 1 réutilisé depuis N4.16 (couple RNG torch 1 / random 0) alors que 2-5 suivent (s/s) : conventions RNG mélangées.
- Non-déterminisme matériel/CUDA résiduel hors rejeu testé, et variabilité d'échantillonnage aux frontières (greedy).
- E80 = 80 paires / 10 mots tenus : ±1 exemple = ±1,25 point ; E160 est indicatif.
- Un seul corpus et un seul jeu d'hyperparamètres : rien ne dit que la stabilité tient ailleurs.

## 6. Limites (non testé)
- 5 seeds seulement (1..5) : borne imparfaite de la variance de seed
- un seul corpus (1264 paires), un seul jeu d'hyperparamètres (800 pas, lot 4, lr 1e-4, terminateur)
- E80 = 80 paires / 10 mots tenus (±1 exemple = ±1,25 point) ; E160 indicatif (160 paires)
- seed 1 réutilisé depuis N4.16 (torch 1 / random 0), seeds 2-5 en (s/s) : conventions RNG mélangées
- un seul GPU (GPU 1), pas de mesure d'incertitude d'évaluation (greedy déterministe)
- Autres corpus, autres couples lot/lr/pas, autres jeux E80/E160, généralisation zéro-shot, oubli catastrophique, calibration, latence.

## 7. Prochaine action
Étendre la mesure à d'autres couples d'hyperparamètres et à un corpus élargi, puis consigner la variance inter-seed comme borne empirique de N4.16 (5 seeds, un corpus, E80 = 80 paires), sans introduire de nouveau seuil.

## 8. Diff d'état — ligne pour en-cours (≤ 60 mots)
N4.17 multi-seed N4.16 (5 seeds) : NEGATIF_N4_17_SEED_SOUS_64 — E80 moyenne 72.20/80 (ecart-type 6.98, min 60, max 77), E160 moyenne 148.00/160 (ecart-type 11.94) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.

## 9. Commit
Aucun (pas de `git add`).

## 10. Blocage
Aucun.
