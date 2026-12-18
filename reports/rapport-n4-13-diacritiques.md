# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80
> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques/q28-diacritiques.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160 ; base q28 0/80.
> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déterministe par fréquence décroissante puis ordre lexicographique dans `data/corpus_fr_train.txt`, hors 49 mots vus et hors 10 mots tenus ni leurs sous-chaînes (vérifié) ; pré-enregistrement horodaté avant entraînement (`work/n4-diacritiques/preregistrement.md`, sha256 `770caf7f...`, écrit 16:45:21 UTC ; entraînement 16:46:03 → 16:47:02 UTC).
> **Contrôle négatif** : base q28 non entraînée 0/80 exact (0/80 préfixe) ; fuite des 10 mots tenus 0 occurrence dans le train augmenté (sous-chaîne insensible à la casse) ; il reste 2 échecs sur E80, tous sur le mot tenu « île » (accent `î` absent des 30 mots ajoutés).
> **Ce qui pourrait le rendre faux** : un seul seed (graines internes 1/0), un seul couple lot/lr, 800 pas, 30 mots ajoutés, E80 = 80 paires / 10 mots tenus fixés (1 item = 1,25 point), un seul run ; évaluation greedy 32 octets ; la sélection top-30 fréquence ne contient aucun `î`, `ç` ni `ù`.
> **Verdict** : `POSITIF_N4_13` — critère pré-enregistré `exact(E80) > 73/80` strictement atteint (78/80), base 0/80, fuite 0 ; 5 des 7 échecs N4.11 corrigés (forêt, désert, crochets île), restent 2 (maj/min île).
> **Ce que ça ne prouve pas** : généralisation zéro-shot des règles, stabilité multi-seed, transfert propre à chaque accent (les 30 mots sont majoritairement é/è/ê ; `î` absent).
> **JSON / tests** : `reports/resultats-n4-13-diacritiques.json` (strict, `allow_nan=False`) · `tools/tests/test_n4_diacritiques.py` 7 tests OK.
> **Fichiers** : `reports/rapport-n4-13-diacritiques.md`, `reports/resultats-n4-13-diacritiques.json`, `tools/n4_diacritiques.py`, `tools/tests/test_n4_diacritiques.py`, `work/n4-diacritiques/` ; aucun fichier existant modifié, aucun commit.

---

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

- Fichier : `work/n4-diacritiques/preregistrement.md`, sha256 `770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c`, horodatage 2026-12-18 16:45:21 UTC.
- Début d'entraînement : 2026-12-18 16:46:03 UTC ; fin : 16:47:02 UTC (`work/n4-diacritiques/train_meta.json`).
- Critère gelé : **positif si et seulement si exact(E80) > 73/80 strictement**, avec base q28 0/80 et fuite 0 ; sinon négatif nommé `NEGATIF_N4_13`, sans requalification.
- Sélection gelée : 30 mots par fréquence décroissante puis lexicographique dans `data/corpus_fr_train.txt` (mots alphabétiques uniques ≥ 3 lettres accentuées, hors vus/tenus et sous-chaînes des tenus).
- Mots retenus : même, modèle, écart, mesuré, était, tête, état, perplexité, été, déjà, après, référence, être, coûte, écrit, résultat, fidélité, entrée, mémoire, échelle, dépôt, coût, clés, défaut, nœud, événements, mêmes, complète, modèles, réseau.
- Vérification : 30 uniques, tous accentués, aucun mot vu/tenu, aucune sous-chaîne d'un tenu dans un mot retenu ni l'inverse.

## 1. Résultats (exact et préfixe, globaux et par règle)

| Jeu | n | exact | préfixe |
|---|---:|---:|---:|
| Base q28 (non entraînée), E80 | 80 | 0/80 (0,00 %) | 0/80 (0,00 %) |
| N4.13, E80 (critère) | 80 | **78/80 (97,50 %)** | **78/80 (97,50 %)** |
| N4.13, E160 (indicatif) | 160 | 153/160 (95,62 %) | 154/160 (96,25 %) |
| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |

### E80 par règle

| Règle | n | exact | préfixe |
|---|---:|---:|---:|
| repete | 10 | 10/10 | 10/10 |
| maj | 10 | 9/10 | 9/10 |
| min | 10 | 9/10 | 9/10 |
| deux | 10 | 10/10 | 10/10 |
| parentheses | 10 | 10/10 | 10/10 |
| guillemets | 10 | 10/10 | 10/10 |
| crochets | 10 | 10/10 | 10/10 |
| trois_fois | 10 | 10/10 | 10/10 |

### E160 par règle (indicatif)

| Règle | n | exact | préfixe |
|---|---:|---:|---:|
| repete | 20 | 20/20 | 20/20 |
| maj | 20 | 18/20 | 18/20 |
| min | 20 | 18/20 | 18/20 |
| deux | 20 | 19/20 | 19/20 |
| parentheses | 20 | 20/20 | 20/20 |
| guillemets | 20 | 20/20 | 20/20 |
| crochets | 20 | 20/20 | 20/20 |
| trois_fois | 20 | 18/20 | 19/20 |

## 2. Échecs restants

E80 (2 échecs, tous sur « île ») :
- `Mets en majuscules : île` — attendu `ÎLE`, obtenu `ÊLE` (préfixe faux).
- `Mets en minuscules : ÎLE` — attendu `île`, obtenu `éle` (préfixe faux).

E160 (7 échecs, indicatif) :
- `Mets en majuscules : île` — attendu `ÎLE`, obtenu `ÊLE`.
- `Mets en majuscules : ÎLE` — attendu `ÎLE`, obtenu `ÊLE`.
- `Mets en minuscules : île` — attendu `île`, obtenu `êle`.
- `Mets en minuscules : ÎLE` — attendu `île`, obtenu `éle`.
- `Écris deux fois : ÎLE` — attendu `ÎLE ÎLE`, obtenu `ÊLE ÊLE`.
- `Écris trois fois : DÉSERT` — attendu `DÉSERT DÉSERT DÉSERT`, obtenu `DÉSERT DÉSERT DÉSERT DÉSERT` (préfixe vrai, exact faux).
- `Écris trois fois : ÎLE` — attendu `ÎLE ÎLE ÎLE`, obtenu `ÊLE ÊLE ÊLE`.

Les 5 échecs N4.11 corrigés : `Répète : forêt` (forêt), `Mets en majuscules : désert` (DÉSERT), `Mets en majuscules : forêt` (FORÊT), `Mets en minuscules : FORÊT` (forêt), `Mets entre crochets : île` ([île]).

## 3. Contrôles négatifs

- **Base q28 non entraînée** : 0/80 exact, 0/80 préfixe sur E80 (`work/n4-diacritiques/eval_base_q28_e80.json`).
- **Fuite mots tenus** : 0 occurrence sur 1264 paires (q + r, casefold) ; les 30 mots ajoutés excluent les 10 tenus et toute sous-chaîne des tenus dans les deux sens (`work/n4-diacritiques/manifeste.json`).
- **Sélection** : 30/30 uniques et accentués, 0 mot vu, 0 mot tenu, 0 sous-chaîne interdite.

## 4. Limites et ce que ça ne prouve pas

- Un seul seed (torch.manual_seed(1), random.Random(0)), un seul couple lot 4 / lr 1e-4, 800 pas, un seul run.
- 30 mots ajoutés seulement, E80 = 80 paires / 10 mots tenus fixés : 1 item vaut 1,25 point de pourcentage.
- La sélection top-30 par fréquence contient é/è/ê/à/û/ô/œ mais aucun `î`, `ç` ni `ù` ; les échecs restants sont précisément `île` (`î`).
- Ne prouve ni la généralisation zéro-shot des règles, ni la stabilité multi-seed, ni un gain à d'autres corpus/tailles de modèle.

## 5. Reproduire

```bash
python3 tools/n4_diacritiques.py --etape preparer    # sélection + corpus + pré-enregistrement
CUDA_VISIBLE_DEVICES=1 python3 tools/n4_diacritiques.py --etape entrainer
CUDA_VISIBLE_DEVICES=1 python3 tools/n4_diacritiques.py --etape evaluer
python3 tools/n4_diacritiques.py --etape rapport --tests-resultat "7 passed"
python3 -m pytest tools/tests/test_n4_diacritiques.py -q
```

## 6. Fichiers livrés

- `tools/n4_diacritiques.py` — générateur déterministe, pré-enregistrement, orchestration entraînement/évaluation, JSON strict.
- `tools/tests/test_n4_diacritiques.py` — 7 tests (sélection, exclusions, transformations, corpus 1264 + fuite 0, verdict strict, résumé par règle, cohérence JSON final).
- `reports/resultats-n4-13-diacritiques.json` — résultats complets, JSON strict.
- `work/n4-diacritiques/` — `preregistrement.md`, `manifeste.json`, `corpus_train_augmente.jsonl`, `corpus_train_accentue_ajoute.jsonl`, `q28-diacritiques.pt`, `train.log`, `train_meta.json`, `eval_*.json/.log`, `synthese.json`.
