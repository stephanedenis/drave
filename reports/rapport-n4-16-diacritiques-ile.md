# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13
> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ; E160 154/160 exact (96,25 %) préfixe 154/160 ; porte ≥ 80 % atteinte mais **baisse de 2 items vs N4.13 (78/80)** ; N4.11 73/80.
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160.
> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus et hors sous-chaînes ; 784 paires N4.11 + 8 règles × 30 × 2 casses = 480 paires = **1264 paires** (volume N4.13 identique ; variante +3 formes par mot = +90 → 1354 documentée non exécutée), graine 0.
> **Contrôle négatif** : base q28 non entraînée 0/80 exact (0/80 préfixe) ; fuite 0 : tenus absents du train augmenté et de la base N4.11, mots sélectionnés absents de la base N4.11, de E80 et de E160.
> **Ce qui pourrait le rendre faux** : un seul seed (torch 1 / random 0), un seul couple lot/lr, 800 pas, un seul run ; E80 = 80 paires / 10 mots tenus (1 item = 1,25 point) ; sélection orientée pour inclure `î` et couvrir tous les accents = risque de sur-ajustement à ce jeu et à ces accents.
> **Verdict** : `NEGATIF_N4_16_BAISSE` — critère pré-enregistré gelé avant entraînement : porte ≥ 80 % exact E80 (≥ 64/80) ET pas de baisse vs N4.13 (≥ 78/80) ; 76/80 passe la porte mais baisse de 2 items vs 78/80, donc négatif nommé honnête, sans requalification ; E160 indicatif 154/160 (+1 vs N4.13 153/160) ne change pas le verdict.
> **Ce que ça ne prouve pas** : qu'ajouter des mots avec `î` améliore le modèle ; que le résultat est stable sur d'autres seeds, hyperparamètres ou jeux ; aucune prétention zéro-shot ni multi-seed.
> **JSON / tests** : `reports/resultats-n4-16-diacritiques-ile.json` (strict, `allow_nan=False`) · `tools/tests/test_n4_diacritiques2.py` 7 tests verts (`work/n4-diacritiques2/tests.log`).
> **Fichiers** : `reports/rapport-n4-16-diacritiques-ile.md`, `reports/resultats-n4-16-diacritiques-ile.json`, `tools/n4_diacritiques2.py`, `tools/tests/test_n4_diacritiques2.py`, `work/n4-diacritiques2/` ; aucun fichier existant modifié, aucun commit.

---

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

- Fichier : `work/n4-diacritiques2/preregistrement.md`, sha256 `2f411cdc8ccbab1c6a9833d50a400ac2614d268e68831b18a0167788070cbbbf`, horodatage 2026-12-18 18:06:43 UTC (sha256 revérifié avant entraînement : identique).
- Entraînement : début 18:06:52 UTC, fin 18:07:50 UTC (`work/n4-diacritiques2/train_meta.json`), protocole et graines internes identiques à N4.13 (800 pas, lot 4, lr 1e-4, terminateur, `torch.manual_seed(1)`, `random.Random(0)`).
- Critère gelé : porte `exact(E80) >= 64/80` (80 %) et pas de baisse vs N4.13 (`>= 78/80`), avec base q28 0/80, fuite 0 et sélection conforme ; positif `POSITIF_N4_16` seulement si `>= 78/80` ; sinon `NEGATIF_N4_16_BAISSE` si `>= 64/80` mais `< 78/80`, `NEGATIF_N4_16_PORTE` si `< 64/80`.
- Sélection gelée : quotas déterministes dans `data/corpus_fr_train.txt` — un mot le plus fréquent par accent requis (é/è/ê/à/â/ç/ù/ô), puis les 3 mots les plus fréquents contenant `î`, puis complément par fréquence décroissante puis ordre lexicographique ; ordre final fréquence décroissante puis lexicographique ; exclusion des vus N4.11 (49), des 30 mots N4.13 et des 10 tenus, et de toute sous-chaîne (dans les deux sens) d'un tenu ou d'un mot N4.13.
- Exception unique pré-enregistrée : `où` (len 2), seul mot à `ù` du corpus (fréquence 1003).
- Mots retenus (30) : où, règle, vérifié, entraînement, vérifie, découpage, delà, vérification, caractères, première, tronqués, chaîne, réel, réponse, critère, densité, corrigé, débit, sémantique, contrôle, linéaire, réservoir, qualité, étendre, hypothèse, entraîné, témoin, tâche, leçon, arrête.
- Couverture des accents : é 17, è 5, ê 1, à 1, â 1, ç 1, ù 1, ô 1, î 3 ; vérification de sélection `conforme=true` (uniques, accentués, dans le corpus, aucun vu/tenu/N4.13, aucune sous-chaîne interdite).

## 1. Résultats (exact et préfixe, globaux et par règle)

| Jeu | n | exact | préfixe |
|---|---:|---:|---:|
| Base q28 (non entraînée), E80 | 80 | 0/80 (0,00 %) | 0/80 (0,00 %) |
| N4.16, E80 (critère) | 80 | **76/80 (95,00 %)** | **76/80 (95,00 %)** |
| N4.16, E160 (indicatif) | 160 | **154/160 (96,25 %)** | **154/160 (96,25 %)** |
| Référence N4.13, E80 | 80 | 78/80 (97,50 %) | 78/80 (97,50 %) |
| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |

### E80 par règle

| Règle | n | exact | préfixe |
|---|---:|---:|---:|
| repete | 10 | 10/10 | 10/10 |
| maj | 10 | 9/10 | 9/10 |
| min | 10 | 8/10 | 8/10 |
| deux | 10 | 10/10 | 10/10 |
| parentheses | 10 | 10/10 | 10/10 |
| guillemets | 10 | 10/10 | 10/10 |
| crochets | 10 | 9/10 | 9/10 |
| trois_fois | 10 | 10/10 | 10/10 |

## 2. Échecs restants et comparaison N4.13

- E80 (4 échecs) : `Mets en majuscules : île` → `ÊLE` (attendu `ÎLE`) ; `Mets en minuscules : FORÊT` → `forrêT` (attendu `forêt`) ; `Mets en minuscules : ÎLE` → `ÎLE` (attendu `île`) ; `Mets entre crochets : île` → `[Île]` (attendu `[île]`).
- E160 (6 échecs) : les 4 ci-dessus (dont `Mets en majuscules : FORÊT` → `FORRÊT` et `Mets en majuscules : ÎLE` → `ÊLE`) plus aucune autre erreur ; 154/160 contre 153/160 pour N4.13.
- Lecture honnête : `î` est mieux repris sur certaines règles (Répète, parenthèses, guillemets, deux, trois_fois passent sur `île`) mais la transformation majuscule/minuscule de `île` échoue encore, et un nouvel échec apparaît sur `FORÊT` en minuscules ; le gain E160 (+1) ne compense pas la baisse E80 (−2) et ne change pas le verdict pré-enregistré.

## 3. Corpus et contrôles de fuite

| Contrôle | Résultat attendu | Mesuré |
|---|---:|---:|
| Base N4.11 conservée | 784 paires | 784 paires (ordre conservé) |
| Ajout 8 règles × 30 × 2 casses | 480 paires | 480 paires (`par_regle` = 158 chacun) |
| Total corpus augmenté | 1264 paires | 1264 paires (sha256 `47b22ca7...`) |
| Fuite tenus dans train augmenté | 0 | 0 occurrence |
| Fuite tenus dans base N4.11 | 0 | 0 occurrence |
| Mots sélectionnés dans base N4.11 / E80 / E160 | 0 / 0 / 0 | 0 / 0 / 0 occurrence |
| Base q28 non entraînée sur E80 | 0/80 | 0/80 exact, 0/80 préfixe |

## 4. Limites (pré-enregistrées)

- Un seul seed (torch 1 / random 0), un seul couple lot/lr (4, 1e-4), 800 pas, un seul run.
- E80 = 80 paires / 10 mots tenus : 1 item = 1,25 point ; E160 indicatif.
- Sélection orientée `î` et couverture d'accents requis : risque de sur-ajustement à ce jeu et à ces accents ; non représentatif d'un gain général.
- Variante « + 3 formes par mot = + 90 paires → 1354 paires » documentée mais non exécutée (volume 1264 conservé pour comparabilité stricte avec N4.13 ; N4.13 = 8 règles × 30 × 2 casses, pas ×3).
- Aucune prétention sur la généralisation zéro-shot des règles ni sur la stabilité multi-seed ; N4.15 montre déjà une variance inter-seed de 72–78/80 sur E80.

## 5. Prochaine action

- Ne pas requalifier ce run ; si l'objectif est de cibler `î`, tester la variante 1354 paires ou un entraînement multi-seed dédié (pré-enregistré séparément), et documenter que la simple inclusion de mots à `î` ne garantit pas un gain au-delà de la variance observée.
