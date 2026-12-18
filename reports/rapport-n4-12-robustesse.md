# N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas
> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 paires) ; référence N4.11 73/80 exact (91,25 %).
> **Mesure** : `tools/sft_natif.py` (corpus 784 paires, lot 4, lr 1e-4, `--terminateur`, GPU 1) puis `work/n4-sft-142m/eval_split.py` greedy 32 o, arrêt sur `\n`, exact/préfixe globaux et par règle sur E80.
> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; 10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, pré-enregistrement horodaté avant entraînement, sorties sous `work/n4-robustesse/`.
> **Contrôle négatif** : base q28 non entraînée 0/80 exact ; base 34 M `mix1024-60k.pt` non entraînée 0/80 exact ; fuite mots tenus 0 occurrence(s) dans le train (attendu 0).
> **Ce qui pourrait le rendre faux** : un seul seed par bras, un seul couple lot/lr, E80 limité à 80 paires / 10 mots tenus, évaluation greedy 32 o, un seul run par bras ; un item vaut 1,25 point de pourcentage sur la porte.
> **Porte (pré-enregistrée ≥ 80 % exact sur E80, ≥ 64/80)** : bras A ✅ atteinte ; bras B ✅ atteinte.
> **Verdict honnête** : Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispositif.
> **JSON / tests** : `reports/resultats-n4-12-robustesse.json` (strict) · `tools/tests/test_n4_robustesse.py` · manifeste `work/n4-robustesse/manifest.json`.
> **Fichiers** : `reports/rapport-n4-12-robustesse.md`, `reports/resultats-n4-12-robustesse.json`, `tools/n4_robustesse.py`, `tools/tests/test_n4_robustesse.py`, `work/n4-robustesse/`.

---

## 0. Pré-enregistrement (écrit avant tout entraînement N4.12, seuils gelés)

**Horodatage d'écriture (UTC)** : 2026-12-18 16:30:44 UTC — rédigé **avant** tout lancement
d'entraînement N4.12. Copie horodatée : `work/n4-robustesse/preregistrement.md`.

**Référence N4.11** : split par donnée, q28 142 M, 800 pas, lot 4, lr 1e-4, terminateur,
graine 1 : **73/80 exact (91,25 %)** sur E80 ; porte pré-enregistrée **≥ 80 % exact (≥ 64/80)**.

### Question

La porte N4.11 (≥ 80 % exact sur E80) est-elle robuste à **(A) une capacité réduite**
(34 M au lieu de 142 M, même budget de 800 pas) et **(B) un entraînement plus long**
(1 200 pas au lieu de 800 sur le même q28 142 M) ? On pose explicitement : **est-ce que
A ou B retombe sous 80 % exact sur E80 ?** Un bras sous la porte est rapporté comme
**négatif nommé**, jamais masqué.

### Deux bras pré-enregistrés

| bras | question | init | corpus | pas | lot | lr | terminateur | évaluation |
|---|---|---|---|---|---|---|---|---|
| **A — capacité** | 34 M suffit-il ? | `work/n2ac/mix1024-60k.pt` (34 M) | `work/n4-couverture/corpus_train_couverture.jsonl` (784 paires) | 800 | 4 | 1e-4 | oui | E80 `work/n4-couverture/eval_tenus_canonique.jsonl` (80 paires) |
| **B — stabilité** | 1 200 pas dégrade-t-il ? | `work/nuit-26-11/q28.pt` (q28, 142 M) | idem (784 paires) | 1 200 | 4 | 1e-4 | oui | idem E80 (80 paires) |

Commandes pré-enregistrées (GPU 1 uniquement, `CUDA_VISIBLE_DEVICES=1`,
`~/gpu-env/bin/python`, `PYTHONPATH=.`) :

- **A** : `tools/sft_natif.py --init work/n2ac/mix1024-60k.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-robustesse/bras-a-34m-800.pt`
- **B** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 1200 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-robustesse/bras-b-142m-1200.pt`
- **Éval** : `work/n4-sft-142m/eval_split.py --modele <checkpoint> --device cuda --jeu E80=work/n4-couverture/eval_tenus_canonique.jsonl --sortie <json>` (greedy 32 octets, arrêt sur `\n`).

### Dispositif gelé et données

- Split par donnée N4.11 rejoué tel quel : **784 paires** train = 8 règles × 49 mots vus × 2 casses
  (98 paires/règle) ; **E80** = 8 règles × 10 mots tenus (10 paires/règle). Mots tenus :
  désert, forêt, neige, nuage, orage, plage, pont, tour, vent, île.
- **Fuite** pré-enregistrée à vérifier : **0 occurrence** des 10 mots tenus dans le corpus
  d'entraînement (sous-chaîne insensible à la casse, `q` et `r`).
- Évaluation **exact et préfixe**, **globaux et par règle**, sur E80 ; la porte porte sur
  l'**exact global E80**.
- Graines fixées par `tools/sft_natif.py` : `torch.manual_seed(1)`, mélange `random.Random(0)`.
- Empreintes SHA-256 : corpus `c92226303cb74df5968faae277f58ebcee489cc56160e90396f00ef3dca67aac` ; E80 `854e7b4bfcb7205c9a77d9b8b668319124c3bc5ea3d9f98df6d9427c12a126cb` ;
  `tools/sft_natif.py` `7ca167dd90fc3f93d6f185c248b0b07a7ca662ab08d8ce673f4837becc647473` ; `work/n4-sft-142m/eval_split.py` `44fd3c69ea12ccde2fb85cf8e87a1f62300d9385fbe5fcd0845266952fc7356e`.
- Sorties, logs et checkpoints uniquement sous `work/n4-robustesse/` ; **aucun checkpoint
  existant n'est modifié** ; aucun commit.

### Critère de succès pré-enregistré (gelé, non révisable)

1. **Porte** : **exact ≥ 80 % sur E80**, soit **≥ 64/80**, évaluée **indépendamment sur chaque bras**.
2. **Observation principale** : si A ou B tombe sous 64/80, c'est un **négatif nommé**
   (bras concerné, exact/préfixe global et par règle) ; aucun seuil n'est déplacé après mesure.
3. **Rapports obligatoires** : exact et préfixe globaux et par règle pour A, B et la référence N4.11.
4. **Contrôles négatifs pré-enregistrés** (doivent échouer) : base q28 non entraînée sur E80
   (0/80 déjà publié, rejoué ici) et base 34 M `mix1024-60k.pt` non entraînée sur E80 ;
   exact attendu **≤ 10 %** (0/80 attendu) ; fuite des 10 mots tenus dans le train = 0 occurrence.

### Limites anticipées

Un seul seed par bras, un seul couple lot/lr, E80 = 80 paires / 10 mots tenus, évaluation
greedy unique ; on ne teste ni multi-seed, ni d'autres capacités/nombres de pas, ni une règle
inédite. Chaque bras ne modifie qu'un facteur par rapport à N4.11 (capacité pour A, nombre de
pas pour B) ; d'autres facteurs (temps de calcul, dynamique d'optimisation) restent confondus.
Seuils gelés avant entraînement.

---

## 1. Résultats mesurés

### 1.1 Globaux sur E80

| modèle | exact | exact % | préfixe | préfixe % | porte ≥ 80 % |
|---|---:|---:|---:|---:|---|
| Bras A — capacité 34 M, 800 pas | 66/80 | 82,50 % | 66/80 | 82,50 % | ✅ atteinte |
| Bras B — stabilité 142 M (q28), 1 200 pas | 70/80 | 87,50 % | 70/80 | 87,50 % | ✅ atteinte |
| Référence N4.11 — q28 142 M, 800 pas | 73/80 | 91,25 % | 73/80 | 91,25 % | ✅ atteinte |
| Base q28 142 M non entraînée | 0/80 | 0,00 % | 0/80 | 0,00 % | contrôle négatif |
| Base 34 M `mix1024-60k.pt` non entraînée | 0/80 | 0,00 % | 0/80 | 0,00 % | contrôle négatif |

### 1.2 Par règle sur E80 (exact et préfixe)

| règle | libellé | A exact | A préfixe | B exact | B préfixe | réf N4.11 exact |
|---|---|---:|---:|---:|---:|---:|
| `repete` | Répète | 9/10 | 9/10 | 9/10 | 9/10 | 9/10 |
| `maj` | Mets en majuscules | 7/10 | 7/10 | 7/10 | 7/10 | 7/10 |
| `min` | Mets en minuscules | 8/10 | 8/10 | 8/10 | 8/10 | 8/10 |
| `deux` | Écris deux fois | 9/10 | 9/10 | 10/10 | 10/10 | 10/10 |
| `parentheses` | Mets entre parenthèses | 7/10 | 7/10 | 9/10 | 9/10 | 10/10 |
| `guillemets` | Mets entre guillemets | 8/10 | 8/10 | 9/10 | 9/10 | 10/10 |
| `crochets` | Mets entre crochets | 9/10 | 9/10 | 9/10 | 9/10 | 9/10 |
| `trois_fois` | Écris trois fois | 9/10 | 9/10 | 9/10 | 9/10 | 10/10 |

### 1.3 Contrôles négatifs et fuite

- **Base q28 non entraînée** (`work/nuit-26-11/q28.pt`) sur E80 : 0/80 exact, 0/80 préfixe (0,00 % exact) — attendu 0/80 (≤ 10 %).
- **Base 34 M non entraînée** (`work/n2ac/mix1024-60k.pt`) sur E80 : 0/80 exact, 0/80 préfixe (0,00 % exact) — attendu 0/80 (≤ 10 %).
- **Fuite mots tenus** : 0 occurrence(s) dans le train (aucun) ; `fuite=false` — attendu 0.
- **Contrôles de non-régression N4.11** (non rejoués ici, publiés) : règle permutée 0/80, inversion de casse 0/20, aléatoire 0/80, sans règle 10/80 (dont 10 recopies `repete`), témoin mots vus 389/392.

### 1.4 Horodatage et preuve d'antériorité

- Pré-enregistrement écrit : **2026-12-18 16:30:44 UTC** (sha256 `fe29cb429278ea26ed1b2d840446994b4ea9e6d4a12591518267ae75420ec70b`).
- Entraînement A : début **2026-12-18 16:30:51 UTC**, fin 2026-12-18 16:31:31 UTC ; évaluation fin 2026-12-18 16:31:41 UTC.
- Entraînement B : début **2026-12-18 16:31:44 UTC**, fin 2026-12-18 16:33:12 UTC ; évaluation fin 2026-12-18 16:33:23 UTC.
- Manifeste : `work/n4-robustesse/manifest.json` ; instantané du rapport avant entraînement : `work/n4-robustesse/rapport-pre-enregistrement.md` (sha256 `762030f20be44b5d1a3ea3207e56ea9d11d0cb115498ff708a96e91133ae1d8a`).
- Empreinte du pré-enregistrement conservé dans ce rapport : `fe29cb429278ea26ed1b2d840446994b4ea9e6d4a12591518267ae75420ec70b`.

## 2. Verdict honnête

Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispositif.

- **Bras A (capacité 34 M, 800 pas)** : 66/80 exact (82,50 %), préfixe 66/80 — porte atteinte.
- **Bras B (stabilité 142 M, 1 200 pas)** : 70/80 exact (87,50 %), préfixe 70/80 — porte atteinte.
- **Comparaison à la référence N4.11** (73/80, 91,25 %) : bras A 66/80 (écart -7 item(s), marge +2 au-dessus du seuil 64/80) ; bras B 70/80 (écart -3 item(s), marge +6 au-dessus du seuil 64/80). B reste sous la référence de 800 pas (-3 item(s)) sans retomber sous la porte.
- Les deux bras sont rapportés intégralement, sans déplacer le seuil de 80 % ; un bras sous la porte reste un négatif publié.

## 3. Limites — ce que ça ne prouve pas

- Un seul seed par bras (`torch.manual_seed(1)`, mélange `Random(0)`), un seul couple lot 4 / lr 1e-4, un seul run : pas de barre d'erreur multi-seed.
- E80 = 80 paires / 10 mots tenus : la résolution est de 1,25 point par item ; un score proche de 80 % reste fragile.
- Un seul protocole d'évaluation greedy 32 octets, arrêt sur `\n`.
- Les bras comparent des budgets de pas (800 vs 1 200) et des capacités (34 M vs 142 M) sans séparer temps de calcul, dynamique d'optimisation ou autres hyperparamètres.
- Ne prouve ni la généralisation zéro-shot à une règle inédite, ni la génération libre, ni la factorisation règle/donnée au-delà de ce split.
