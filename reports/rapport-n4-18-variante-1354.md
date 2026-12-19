# N4.18 — Variante 1354 paires (+3 formes par mot) : 72/80 exact E80, négatif nommé
> **Chiffre** : 72/80 exact (90,00 %) et préfixe 72/80 sur E80 ; E160 152/160 exact (95,00 %) préfixe 152/160 ; **−4 items vs N4.16 (76/80)** et **−6 items vs N4.13 (78/80)** ; E160 −2 vs N4.16 (154/160), −1 vs N4.13 (153/160).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques3/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques3/q28-diacritiques-1354.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160.
> **Dispositif** : mêmes 30 mots accentués N4.16 (dont 3 avec `î`), mêmes exclusions/fuite 0 ; base N4.11 784 paires + 8 règles × 30 × 2 casses = 480 paires + **90 paires +3 formes par mot** (forme capitalisée `Mot` sous `Répète`, `Mets en majuscules`, `Mets en minuscules`, définition gelée avant run) = **1354 paires** (sha256 `a3c0cb44…`), mélange `random.Random(0)`, graine 0, init `q28.pt`, seed interne torch 1 / random 0, GPU 1.
> **Contrôle négatif** : base q28 non entraînée 0/80 exact (0/80 préfixe) ; fuite 0 : tenus absents du train augmenté (0) et de la base N4.11 (0), mots sélectionnés absents de la base N4.11, de E80 et de E160 (0/0/0).
> **Ce qui pourrait le rendre faux** : un seul seed (torch 1 / random 0), un seul couple lot/lr, 800 pas, un seul run ; E80 = 80 paires / 10 mots tenus (1 item = 1,25 point) ; interprétation gelée des « 3 formes » (une seule forme capitalisée sous 3 règles) ; la baisse peut relever de la variance inter-seed N4.17 (moyenne 72,20/80, min 60, max 77) et non de la variante elle-même ; le volume +90 paires n'est pas isolé d'un changement de distribution de casse.
> **Verdict** : `NEGATIF_N4_18_BAISSE` — critère pré-enregistré gelé avant entraînement : `POSITIF_N4_18` seulement si `exact(E80) >= 78/80` (≥ N4.13) avec base 0/80 et fuite 0 ; 72/80 < 78/80, donc négatif nommé honnête, sans requalification ; 72/80 est aussi sous N4.16 (76/80).
> **Ce que ça ne prouve pas** : que la variante 1354 paires est intrinsèquement moins bonne qu'une autre définition des « 3 formes » ; que le résultat est stable sur d'autres seeds, hyperparamètres ou jeux ; aucune prétention zéro-shot ni multi-seed.
> **JSON / tests** : `reports/resultats-n4-18-variante-1354.json` (strict, `allow_nan=False`) · `tools/tests/test_n4_diacritiques3.py` 5 tests verts (`work/n4-diacritiques3/tests.log`).
> **Fichiers** : `reports/rapport-n4-18-variante-1354.md`, `reports/resultats-n4-18-variante-1354.json`, `tools/n4_diacritiques3.py`, `tools/tests/test_n4_diacritiques3.py`, `work/n4-diacritiques3/` ; aucun fichier existant modifié, aucun commit.

---

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

- Fichier : `work/n4-diacritiques3/preregistrement.md`, sha256 `66e8e7d5d908a72f86c3d8182dbd3b5ca47700755ce8f4ef22847a9535cb580b`, écrit 2026-12-19 00:22:31 UTC (sha256 revérifié avant entraînement : identique).
- Entraînement : début 00:22:40 UTC, fin 00:24:26 UTC (`work/n4-diacritiques3/train_meta.json`), GPU 1, protocole et graines internes identiques à N4.13/N4.16.
- Critère gelé : `POSITIF_N4_18` si `exact(E80) >= 78/80` (≥ N4.13), base q28 0/80, fuite 0, sélection conforme ; `NEGATIF_N4_18_BAISSE` si 64..77 ; `NEGATIF_N4_18_PORTE` si < 64 ; `INVALIDE_*` si contrôle échoue.
- Définition gelée des 90 paires : pour chaque mot, forme à capitale initiale `Mot` sous 3 règles (`Répète : Mot`, `Mets en majuscules : Mot`, `Mets en minuscules : Mot`) ; les 480 paires 8 règles × 30 × 2 casses restent inchangées ; mélange des 570 paires avec `random.Random(0)` puis base 784 conservée.

## 1. Résultats (exact et préfixe, globaux et par règle)

| Jeu | n | exact | préfixe |
|---|---:|---:|---:|
| Base q28 (non entraînée), E80 | 80 | 0/80 (0,00 %) | 0/80 (0,00 %) |
| N4.18, E80 (critère) | 80 | **72/80 (90,00 %)** | **72/80 (90,00 %)** |
| N4.18, E160 (indicatif) | 160 | **152/160 (95,00 %)** | **152/160 (95,00 %)** |
| Référence N4.16, E80 | 80 | 76/80 (95,00 %) | 76/80 (95,00 %) |
| Référence N4.13, E80 | 80 | 78/80 (97,50 %) | 78/80 (97,50 %) |
| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |

### E80 par règle

| Règle | n | exact | préfixe |
|---|---:|---:|---:|
| repete | 10 | 10/10 | 10/10 |
| maj | 10 | 9/10 | 9/10 |
| min | 10 | 9/10 | 9/10 |
| deux | 10 | 9/10 | 9/10 |
| parentheses | 10 | 9/10 | 9/10 |
| guillemets | 10 | 9/10 | 9/10 |
| crochets | 10 | 9/10 | 9/10 |
| trois_fois | 10 | 8/10 | 8/10 |

## 2. Échecs restants et comparaison N4.16 / N4.13

- E80 (8 échecs) : `Mets en majuscules : île` → `ÊLE` (attendu `ÎLE`) ; `Mets en minuscules : ÎLE` → `ÎLE` (attendu `île`) ; `Écris deux fois : île` → `Île Île` ; `Mets entre parenthèses : île` → `(Île)` ; `Mets entre guillemets : île` → `« Île »` ; `Mets entre crochets : île` → `[Île]` ; `Écris trois fois : tour` → `tour tour` ; `Écris trois fois : île` → `île Île Île`.
- E160 (8 échecs) : les mêmes 8 échecs (152/160), contre 6 échecs / 154/160 pour N4.16.
- Lecture honnête : plusieurs échecs sur `île` produisent la forme capitalisée `Île` au lieu de `île` ; l'ajout des 90 paires en capitale initiale (`Mot`) n'améliore pas la casse des mots tenus et coïncide avec davantage d'erreurs de casse sur `île` ; 72/80 reste dans la plage de variance inter-seed de N4.17 (60–77/80, moyenne 72,20/80).

## 3. Corpus et contrôles de fuite

| Contrôle | Résultat attendu | Mesuré |
|---|---:|---:|
| Base N4.11 conservée | 784 paires | 784 paires (ordre conservé) |
| Ajout 8 règles × 30 × 2 casses + 90 paires | 570 paires | 570 paires (480 + 90) |
| Total corpus augmenté | 1354 paires | 1354 paires (sha256 `a3c0cb44…`) |
| Questions dupliquées | 0 | 0 |
| Fuite tenus dans train augmenté | 0 | 0 occurrence |
| Fuite tenus dans base N4.11 | 0 | 0 occurrence |
| Mots sélectionnés dans base N4.11 / E80 / E160 | 0 / 0 / 0 | 0 / 0 / 0 occurrence |
| Base q28 non entraînée sur E80 | 0/80 | 0/80 exact, 0/80 préfixe |

## 4. Limites (pré-enregistrées)

- Un seul seed (torch 1 / random 0), un seul couple lot/lr (4, 1e-4), 800 pas, un seul run.
- E80 = 80 paires / 10 mots tenus : 1 item = 1,25 point ; E160 indicatif.
- Définition des 90 paires (+3 par mot : forme capitalisée sous `repete`/`maj`/`min`) gelée avant run ; d'autres interprétations de « +3 formes par mot » ne sont pas testées.
- Volume +90 paires : effet volume et effet formes/casse non séparés ; sélection orientée `î`/accents.
- Aucune prétention sur la généralisation zéro-shot des règles ni sur la stabilité multi-seed.

## 5. Prochaine action

- Ne pas requalifier ce run ; comparer éventuellement la variante 1354 à N4.16 sur plusieurs seeds (même définition gelée), ou pré-enregistrer une définition alternative des « 3 formes » (ex. formes fléchies/casse capitalisée seule) avant tout nouveau run.
