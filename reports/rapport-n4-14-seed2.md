# N4.14 — Stabilité au second seed (seed=2) du train N4.13

**Mesure** : 2026-12-18 16:58:18 UTC — GPU 1 (`CUDA_VISIBLE_DEVICES=1`), `~/gpu-env/bin/python`.

## 1. Fait
Entraînement du même corpus `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires) depuis
`work/nuit-26-11/q28.pt` avec **seed=2** (`torch.manual_seed(2)`, `random.Random(2)`), 800 pas,
lot 4, lr 1e-4, terminateur `\n` ; évaluation greedy 32 octets sur E80 et E160.
**Verdict** : `POSITIF_N4_14_SEED2` — E80 seed=2 = **73/80 (91.25 %)**, E160 =
146/160 (91.25 %), seuil pré-enregistré 64/80.

## 2. Fichiers
- Créés : `tools/n4_seed2.py`, `tools/tests/test_n4_seed2.py`, `work/n4-seed2/preregistrement.md`,
  `work/n4-seed2/q28-seed2.pt`, `work/n4-seed2/train.log`, `work/n4-seed2/train_meta.json`,
  `work/n4-seed2/eval_seed2.json`, `work/n4-seed2/eval_base.json`,
  `reports/rapport-n4-14-seed2.md`, `reports/resultats-n4-14-seed2.json`.
- Modifiés : aucun. Commit : aucun.

## 3. Mesure
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_seed2.py --etape tout
```
- E80 : seed=2 73/80 (91.25 %) vs seed=1 78/80
  (97.50 %) ; delta -5.
- E160 (indicatif) : seed=2 146/160 (91.25 %) vs seed=1
  153/160.
- Préfixe E80 seed=2 : 73/80 (91.25 %).

| Règle | Exact E80 seed=2 | % |
|---|---|---|
| repete | 9/10 | 90.00 % |
| maj | 9/10 | 90.00 % |
| min | 9/10 | 90.00 % |
| deux | 9/10 | 90.00 % |
| parentheses | 10/10 | 100.00 % |
| guillemets | 9/10 | 90.00 % |
| crochets | 9/10 | 90.00 % |
| trois_fois | 9/10 | 90.00 % |

Échecs E80 seed=2 :
- `Répète : île` : attendu `île`, obtenu `êle` (règle repete, préfixe=False)
- `Mets en majuscules : île` : attendu `ÎLE`, obtenu `ÊLE` (règle maj, préfixe=False)
- `Mets en minuscules : ÎLE` : attendu `île`, obtenu `êle` (règle min, préfixe=False)
- `Écris deux fois : île` : attendu `île île`, obtenu `île êle` (règle deux, préfixe=False)
- `Mets entre guillemets : île` : attendu `« île »`, obtenu `« êle »` (règle guillemets, préfixe=False)
- `Mets entre crochets : île` : attendu `[île]`, obtenu `[êle]` (règle crochets, préfixe=False)
- `Écris trois fois : île` : attendu `île île île`, obtenu `île île êle` (règle trois_fois, préfixe=False)

## 4. Contrôles négatifs
- Base q28 non entraînée sur E80 : **0/80** (attendu 0/80) — ok=True.
- Fuite mots tenus dans le train : **0** occurrence(s)
  (sous-chaîne insensible à la casse, 1264 paires) — ok=True.
- Comparaison seed=1 : 78/80 (97,50 %), positif N4.13 ; seed=2 ci-dessus.

## 5. Ce qui pourrait rendre faux
- Instabilité d'optimisation (seed, ordre d'échantillonnage, non-déterminisme CUDA) : un seul
  second seed ne borne pas la variance entre seeds.
- Corpus/E80 de petite taille (1264 paires, 80 paires, 10 mots tenus) : ±1 exemple = ±1,25 point.
- Réutilisation de l'évaluation seed=1 existante (non ré-exécutée ici) pour la comparaison.

## 6. Limites (non testé)
- Plus de deux seeds, autres couples lot/lr, autres pas, autres corpus, autres jeux E80/E160.
- Généralisation zéro-shot, oubli catastrophique, calibration, latence.

## 7. Prochaine action
Répéter le protocole sur au moins 3 seeds supplémentaires (3–5) avec le même pré-enregistrement
et reporter moyenne/écart-type de l'exact E80 avant de conclure à la stabilité multi-seed.

## 8. Diff d'état — ligne pour en-cours (≤ 60 mots)
N4.14 seed=2 : POSITIF_N4_14_SEED2 — E80 73/80 (91.25 %), base 0/80, fuite 0, seed=1 78/80 ; deux seeds seulement, pas preuve multi-seed complète.

## 9. Commit
Aucun (pas de `git add`).

## 10. Blocage
Aucun.
