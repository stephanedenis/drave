# N4.15 — Stabilité multi-seed (5 seeds) de N4.13/N4.14

**Fiche verdict**
- **Chiffre** : exact(E80) moyenne = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) moyenne = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/160 ; verdict `POSITIF_N4_15_MULTISEED_5SEEDS`.
- **Mesure** : seeds 1 (N4.13) et 2 (N4.14) réutilisés ; seeds 3, 4, 5 entraînés et évalués ici ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires), init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur `\n`, E80 80 paires / E160 160 paires via `work/n4-sft-142m/eval_split.py` (greedy 32 octets).
- **Contrôle négatif** : base q28 = 0/80 sur E80 (0/160 sur E160) ; fuite mots tenus = 0 ; rejeu déterministe seed 3 : poids identiques=True, sorties identiques=True ; JSON strict ok=True.
- **Ce qui pourrait le rendre faux** : 5 seeds seulement, seeds 1/2 réutilisés avec couples RNG différents (1/0 et 2/2), variance résiduelle d'optimisation, E80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres.

## 1. Fait
Verdict `POSITIF_N4_15_MULTISEED_5SEEDS` — POSITIF_N4_15_MULTISEED_5SEEDS : 5 seeds >= 64/80, moyenne E80 75.00/80 (ecart-type 2.55). Moyenne E80 = 75.00/80, écart-type = 2.55, min 72/80, max 78/80 ; E160 moyenne = 146.60/160, écart-type = 4.22, min 142/160, max 153/160.

## 2. Fichiers
- Créés : `tools/n4_multiseed.py`, `tools/tests/test_n4_multiseed.py`, `work/n4-multiseed/` (pré-enregistrement, checkpoints seeds 3-5, logs, évaluations, rejeu déterministe), `reports/rapport-n4-15-multiseed.md`, `reports/resultats-n4-15-multiseed.json`.
- Modifiés : aucun. Commit : aucun (pas de `git add`).

## 3. Mesure
Commande :
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout
```
| Seed | RNG torch/random | E80 exact | E160 exact | Source |
|---|---|---|---|---|
| 1 | 1/0 | 78/80 (97.50 %) | 153/160 (95.62 %) | N4.13 (tools/sft_natif.py, évaluation existante) |
| 2 | 2/2 | 73/80 (91.25 %) | 146/160 (91.25 %) | N4.14 (tools/n4_seed2.py, évaluation existante) |
| 3 | 3/3 | 72/80 (90.00 %) | 144/160 (90.00 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |
| 4 | 4/4 | 77/80 (96.25 %) | 148/160 (92.50 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |
| 5 | 5/5 | 75/80 (93.75 %) | 142/160 (88.75 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |

| Jeu | n | Exact moyen | Écart-type (pop.) | Exact % moyen | Min – max |
|---|---|---|---|---|---|
| E80 | 80 | 75.00/80 | 2.55 (2.28) | 93.75 % | 72/80 – 78/80 |
| E160 | 160 | 146.60/160 | 4.22 (3.77) | 91.62 % | 142/160 – 153/160 |

| Règle | E80 exact moyen (min, max) | E160 exact moyen (min, max) |
|---|---|---|
| `repete` | 9.80/10 (min 9, max 10) | 19.00/20 (min 18, max 20) |
| `maj` | 9.00/10 (min 9, max 9) | 17.80/20 (min 17, max 18) |
| `min` | 8.60/10 (min 8, max 9) | 17.60/20 (min 17, max 18) |
| `deux` | 9.40/10 (min 9, max 10) | 17.80/20 (min 15, max 19) |
| `parentheses` | 9.80/10 (min 9, max 10) | 19.40/20 (min 18, max 20) |
| `guillemets` | 9.60/10 (min 9, max 10) | 19.00/20 (min 18, max 20) |
| `crochets` | 9.40/10 (min 9, max 10) | 18.60/20 (min 18, max 20) |
| `trois_fois` | 9.40/10 (min 9, max 10) | 17.40/20 (min 16, max 18) |

Échecs exacts E80 :
- seed 1 (2 échec(s) E80) : `Mets en majuscules : île` attendu `ÎLE` obtenu `ÊLE` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `éle`
- seed 2 (7 échec(s) E80) : `Répète : île` attendu `île` obtenu `êle` ; `Mets en majuscules : île` attendu `ÎLE` obtenu `ÊLE` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `êle` ; `Écris deux fois : île` attendu `île île` obtenu `île êle` ; `Mets entre guillemets : île` attendu `« île »` obtenu `« êle »` ; `Mets entre crochets : île` attendu `[île]` obtenu `[êle]` ; `Écris trois fois : île` attendu `île île île` obtenu `île île êle`
- seed 3 (8 échec(s) E80) : `Mets en majuscules : île` attendu `ÎLE` obtenu `Êle` ; `Mets en minuscules : VENT` attendu `vent` obtenu `ventral` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `êle` ; `Écris deux fois : île` attendu `île île` obtenu `île êle` ; `Mets entre parenthèses : île` attendu `(île)` obtenu `(êle)` ; `Mets entre guillemets : île` attendu `« île »` obtenu `« êle »` ; `Mets entre crochets : île` attendu `[île]` obtenu `[êle]` ; `Écris trois fois : île` attendu `île île île` obtenu `êle êle êle`
- seed 4 (3 échec(s) E80) : `Mets en majuscules : île` attendu `ÎLE` obtenu `ÊLE` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `êle` ; `Mets entre crochets : île` attendu `[île]` obtenu `[êle]`
- seed 5 (5 échec(s) E80) : `Mets en majuscules : île` attendu `ÎLE` obtenu `Êle` ; `Mets en minuscules : VENT` attendu `vent` obtenu `ventre` ; `Mets en minuscules : ÎLE` attendu `île` obtenu `ête` ; `Écris deux fois : île` attendu `île île` obtenu `île êle` ; `Écris trois fois : île` attendu `île île île` obtenu `île èle êle`

## 4. Contrôles négatifs
- Base q28 non entraînée : E80 = **0/80**, E160 = **0/160** (source `work/n4-seed2/eval_base.json`) — ok=True.
- Fuite des mots tenus dans le corpus : **0** occurrence(s) sur 1264 paires (sous-chaîne insensible à la casse (casefold) sur q + ' ' + r) — ok=True.
- Déterminisme : rejeu complet du seed 3 (`work/n4-multiseed/determinisme/seed3-rejeu/q28-seed3.pt`) ; poids identiques=True, sha256 identiques=True, sorties d'évaluation identiques=True — ok=True.
- JSON strict : lectures et écritures avec `allow_nan=False`, refus NaN/Infinity et relecture validée — ok=True.
- Critère pré-enregistré : rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_15_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict.

## 5. Ce qui pourrait le rendre faux
- La variance entre seeds est estimée sur 5 seeds seulement ; un seed isolé sous la porte N4 aurait déclenché le négatif nommé `NEGATIF_N4_15_SEED_SOUS_64` (aucun ici : seeds sous seuil = []).
- Seeds 1 et 2 réutilisés depuis leurs évaluations antérieures (couples RNG 1/0 et 2/2) alors que 3-5 utilisent (s/s) : la distribution mélange deux conventions RNG, sans ré-entraînement des seeds 1-2 ici.
- Non-déterminisme matériel/CUDA résiduel hors rejeu testé, et variabilité d'échantillonnage aux frontières (greedy).
- E80 = 80 paires / 10 mots tenus : ±1 exemple = ±1,25 point ; E160 est indicatif et secondaire.
- Un seul corpus et un seul jeu d'hyperparamètres : rien ne dit que la stabilité tient ailleurs.

## 6. Limites (non testé)
- 5 seeds seulement (1..5) : borne imparfaite de la variance de seed
- un seul corpus (1264 paires), un seul jeu d'hyperparamètres (800 pas, lot 4, lr 1e-4, terminateur)
- E80 = 80 paires / 10 mots tenus (±1 exemple = ±1,25 point) ; E160 indicatif (160 paires)
- seeds 1 (torch 1 / random 0) et 2 (2/2) réutilisés depuis leurs évaluations antérieures, non ré-exécutées ici
- un seul GPU (GPU 1), pas de mesure d'incertitude d'évaluation (greedy déterministe)
- Autres corpus, autres couples lot/lr/pas, autres jeux E80/E160, généralisation zéro-shot, oubli catastrophique, calibration, latence.

## 7. Prochaine action
Étendre la mesure à d'autres couples d'hyperparamètres (pas, lot, lr) et à un corpus élargi, puis consigner la variance inter-seed comme borne empirique (5 seeds, un corpus, E80 = 80 paires), sans introduire de nouveau seuil.

## 8. Diff d'état — ligne pour en-cours (≤ 60 mots)
N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.

## 9. Commit
Aucun (pas de `git add`).

## 10. Blocage
Aucun.
