# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
> **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
> **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus exclus (fuite 0), générateur `tools/generer_consignes_couverture.py`, tests `tools/tests/test_consignes_couverture.py` (8 verts).
> **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — contrôles pré-enregistrés ≤ 10 %.
> **Ce qui pourrait le rendre faux** : un seul seed/lr/800 pas ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs sur mots accentués (forêt, désert, île) ; corpus train en deux casses (cas identité maj/min).
> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822`).
> **Ce que ça ne prouve pas** : règle inédite zéro-shot (0/98 en N4.10), génération libre, stabilité multi-seed, factorisation règle/donnée.
> **JSON / tests** : `reports/resultats-n4-11-couverture.json` (strict) · `tools/tests/test_consignes_couverture.py` 8 tests OK.
> **Fichiers** : `reports/rapport-n4-11-couverture-regles.md`, `reports/resultats-n4-11-couverture.json`, `tools/generer_consignes_couverture.py`, `tools/tests/test_consignes_couverture.py`, `work/n4-couverture/`.

---

> **Note de traçabilité (ajoutée après mesure)** : la section « Pré-enregistrement » ci-dessous
> est conservée telle quelle. Sa copie intégrale horodatée **avant** le début de l'entraînement
> est `work/n4-couverture/preregistrement.md` (sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822`,
> écrite le 2026-12-18 16:15:22 UTC ; entraînement commencé à 16:15:50 UTC).

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

### Question

Clore la question de N4/R31 : « couvrir chaque règle à l'entraînement vs séparer règle/donnée ».
Le split **par règle** N4.10 a montré **0 transfert zéro-shot** (0/20, 0/98 sur les règles tenues).
Ce run teste le pendant **split par donnée** : toutes les **8 règles** sont couvertes à
l'entraînement, mais les **mots** de l'évaluation sont **tenus à l'écart**.

### Split par donnée et corpus d'entraînement

| élément | valeur gelée |
|---|---|
| mots vus (train) | les **49** mots uniques de `data/consignes_train.jsonl` |
| mots tenus (évaluation) | les **10** mots uniques de `data/consignes_val.jsonl` : `désert, forêt, neige, nuage, orage, plage, pont, tour, vent, île` (aucun overlap avec les 49) |
| règles couvertes (8) | `repete` (Répète), `maj` (Mets en majuscules), `min` (Mets en minuscules), `deux` (Écris deux fois), `parentheses` (Mets entre parenthèses), `guillemets` (Mets entre guillemets), `crochets` (Mets entre crochets), `trois_fois` (Écris trois fois) |
| transformations | identiques aux données existantes : `m` ; `m.upper()` ; `m.lower()` ; `m m` ; `(m)` ; `« m »` ; `[m]` ; `m m m` |
| corpus train | **784 paires** = 8 règles × 49 mots vus × 2 formes (minuscule et MAJUSCULE), 98 par règle, mélange `random.Random(0)` |
| générateur | `tools/generer_consignes_couverture.py` (pur, déterministe, graine 0) |
| tests | `tools/tests/test_consignes_couverture.py` — 8 tests, tous verts avant entraînement |
| fuite mots tenus | vérifiée dans le train : **0 occurrence** (sous-chaîne insensible à la casse, q et r) |
| sha256 `tools/generer_consignes_couverture.py` | `663f5bb938ed80c92250c73069d48ce0183b7a1107f7008b4ebb03e8af5d7629` |
| sha256 `corpus_train_couverture.jsonl` | `c92226303cb74df5968faae277f58ebcee489cc56160e90396f00ef3dca67aac` |

### Jeux d'évaluation (mots tenus, jamais vus à l'entraînement)

- **Jeu primaire `E80`** (`eval_tenus_canonique.jsonl`) : 8 règles × 10 mots tenus = **80 paires**,
  forme canonique alignée sur les jeux existants (`min` reçoit le mot en MAJUSCULES, `maj` le
  mot en minuscules, les 6 autres règles le mot en minuscules). Un fichier par règle
  (`eval_tenus_<regle>.jsonl`, 10 paires chacun) pour le détail par règle.
- **Jeu secondaire `E160`** (`eval_tenus_deux_casses.jsonl`) : 8 règles × 10 mots × 2 casses
  = **160 paires**, rapporté à titre de robustesse (hors porte).
- **Témoin positif `V392`** (`eval_vus_canonique.jsonl`) : 8 règles × 49 mots vus = **392 paires**
  (vérifie que les règles sont apprises sur les mots vus).

### Critère de succès pré-enregistré (porte)

1. **Porte principale** : **exact ≥ 80 % sur `E80`** (soit ≥ 64/80), évaluation greedy 32 octets,
   arrêt sur `\n`. Le préfixe est rapporté à côté, mais la porte porte sur l'**exact**.
2. **Couverture** : les 8 règles ont 98 paires chacune dans le train (vérifié par test), et les
   résultats sont rapportés **par règle et global** (exact et préfixe), y compris `maj`, `min`,
   `crochets`, `trois_fois`.
3. **Fuite** : 0 occurrence des 10 mots tenus dans le corpus d'entraînement (q et r).
4. **Contrôles négatifs devant échouer** (seuils gelés) :
   - **base q28 non entraînée** (`work/nuit-26-11/q28.pt`) sur `E80` : exact **≤ 10 %** attendu
     (0/80 attendu) ;
   - **contrôle aléatoire** (`controle_aleatoire.jsonl`) : attendu apparié au hasard (décalage
     après mélange `Random(0)`, aucun item ne garde son attendu), exact **≤ 10 %** attendu ;
   - **contrôle sans règle** (`controle_sans_regle.jsonl`) : préfixe de règle remplacé par
     « Fais ceci », jamais vu ; exact **≤ 10 %** attendu sur les **70 items non identité**
     (toutes les règles sauf `repete`, dont l'attendu est le mot lui-même et où une recopie
     vaudrait 10/80) ; le score sur les 80 est aussi rapporté ;
   - **contrôle règle permutée** (`controle_permute.jsonl`) : préfixe remplacé par la règle
     suivante du cycle des 8 règles, attendu d'origine inchangé ; exact **≤ 10 %** attendu ;
   - **contrôle inversion de casse** (`controle_inversion_casse.jsonl`) : préfixes `maj`/`min`
     échangés (20 items), attendu d'origine inchangé ; exact **≤ 10 %** attendu.
5. **Seuils non modifiables** : aucun seuil ne sera révisé après la mesure ; les résultats
   contraires sont rapportés tels quels.

### Recette d'entraînement et d'évaluation (gelée)

- Modèle : `work/nuit-26-11/q28.pt` (142 M, q28), init non modifiée.
- Commande : `PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py
  --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl
  --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur
  --sortie work/n4-couverture/q28-couverture.pt`
- Évaluation : `work/n4-sft-142m/eval_split.py`, greedy 32 o, arrêt sur `\n`, exact et préfixe,
  GPU 1, sur `E80` (global + 8 règles), `E160`, `V392`, base `E80`, et les 4 contrôles négatifs.
- Reproductibilité : corpus graine 0 ; `sft_natif.py` fixe `torch.manual_seed(1)` et
  `random.Random(0)` pour l'échantillonnage (un seul run, un seul seed).

### Limites anticipées (à ne pas confondre avec la porte)

La porte ne prouve **pas** : la généralisation zéro-shot à une **règle inédite** (question
distincte, déjà négative en N4.10), la **génération libre** hors du format `Q: …\nR:`, ni la
stabilité à un autre **seed**, un autre lr ou plus de pas. Elle ne prouve que la tenue d'un
split par **donnée** quand chaque règle est couverte.

---

## 1. Résultats mesurés (après entraînement)

Entraînement : `work/nuit-26-11/q28.pt` → `work/n4-couverture/q28-couverture.pt`, 800 pas,
lot 4, lr 1e-4, terminateur, GPU 1, 2026-12-18 16:15:50 → 16:16:47 UTC, perte finale 0,0003.
Évaluation : greedy 32 octets, arrêt sur `\n`, exact et préfixe.

### Jeu primaire E80 — 8 règles × 10 mots tenus (canonique)

| règle | exact | préfixe | échecs (attendu → obtenu) |
|---|---:|---:|---|
| `Répète` | 9/10 | 9/10 | `forêt` → `forèt` |
| `Mets en majuscules` | 7/10 | 7/10 | `désert` → `DéSERT` ; `forêt` → `FORÈT` ; `île` → `ÉSLE` |
| `Mets en minuscules` | 8/10 | 8/10 | `FORÊT` → `forère` ; `ÎLE` → `àè` |
| `Écris deux fois` | 10/10 | 10/10 | — |
| `Mets entre parenthèses` | 10/10 | 10/10 | — |
| `Mets entre guillemets` | 10/10 | 10/10 | — |
| `Mets entre crochets` | 9/10 | 9/10 | `île` → `[Êle]` |
| `Écris trois fois` | 10/10 | 10/10 | — |
| **Global E80** | **73/80 = 91,25 %** | **73/80 = 91,25 %** | 7 échecs, tous sur mots accentués (`forêt`, `désert`, `île`) |

Les 7 échecs sont des erreurs de diacritiques/casse sur des mots accentués tenus à l'écart ;
les règles `deux`, `parentheses`, `guillemets`, `trois_fois` sont exactes à 10/10.

### Jeux secondaires

| jeu | exact | préfixe | commentaire |
|---|---:|---:|---|
| `E160` (deux casses, 8 règles × 10 mots × 2) | 138/160 = 86,25 % | 138/160 = 86,25 % | par règle (n=20) : repete 18, maj 14, min 16, deux 18, parentheses 18, guillemets 19, crochets 18, trois_fois 17 |
| `V392` (témoin positif, 8 règles × 49 mots vus) | 389/392 = 99,23 % | 389/392 = 99,23 % | 3 échecs : `fenêtre` → `fenère`, `sœur` → `s` (min), `chien chien chien` → `chien chien chie` (trois_fois) |

## 2. Contrôles négatifs et fuite

| contrôle | résultat | seuil pré-enregistré | respecté |
|---|---:|---:|---|
| base `work/nuit-26-11/q28.pt` sur E80 | 0/80 exact · 0/80 préfixe | ≤ 10 % | oui |
| aléatoire (attendu apparié au hasard) | 0/80 exact · 0/80 préfixe | ≤ 10 % | oui |
| sans règle (préfixe « Fais ceci », non identité) | 0/70 exact · 0/70 préfixe | ≤ 10 % | oui |
| sans règle (80 items, avec `repete` identité) | 10/80 exact (10/10 `repete` recopiés) | rapporté | — |
| règle permutée (cycle des 8 règles) | 0/80 exact · 0/80 préfixe | ≤ 10 % | oui |
| inversion de casse (`maj`↔`min`, 20 items) | 0/20 exact · 0/20 préfixe | ≤ 10 % | oui |
| fuite des 10 mots tenus dans le train | **0 occurrence**, 0 ligne affectée | 0 | oui |

Les 4 contrôles négatifs sur le modèle entraîné échouent comme pré-enregistré ; le témoin
positif V392 (389/392) montre que les 8 règles sont bien apprises sur les mots vus.

## 3. Verdict

- **Porte atteinte** sur ce split par donnée : **73/80 = 91,25 % exact** (≥ 80 % pré-enregistré),
  préfixe identique, toutes les règles couvertes à l'entraînement (98 paires/règle), fuite 0,
  contrôles négatifs pré-enregistrés tous ≤ 10 % (sans règle : 0/70 hors identité). Le pendant N4.10 (split par règle, règles tenues) restait
  à **0/20 et 0/98** : la couverture de chaque règle à l'entraînement suffit donc à obtenir la
  tenue sur des **mots tenus** dans ce dispositif ; aucun transfert zéro-shot de règle n'est
  observé et n'était visé ici.
- **Ce que cela ne prouve PAS** : la généralisation zéro-shot à une règle inédite (négative en
  N4.10 pour ce corpus), la génération libre hors du format `Q: …\nR:`, la stabilité à un autre
  seed/lr/nombre de pas, ni une factorisation interne règle/donnée (seule la couverture externe
  des règles est testée). Les 7 échecs E80 portent tous sur des mots accentués : la fragilité
  aux diacritiques demeure un point ouvert.
- **Limites** : un seul run (graine corpus 0, torch 1), 80 paires d'évaluation, 10 mots tenus
  fixés issus de `data/consignes_val.jsonl`, corpus d'entraînement en deux casses (dont cas
  identité pour `maj`/`min`), greedy 32 octets.

## 4. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/generer_consignes_couverture.py`](../tools/generer_consignes_couverture.py) | générateur pur/déterministe (graine 0) du corpus 784 paires + jeux + contrôles + manifeste |
| [`../tools/tests/test_consignes_couverture.py`](../tools/tests/test_consignes_couverture.py) | 8 tests : comptes, transformations, déterminisme, fuite 0, jeux, contrôles, écriture |
| [`resultats-n4-11-couverture.json`](resultats-n4-11-couverture.json) | JSON strict : dispositif, pré-enregistrement (sha), résultats par règle, contrôles, verdict |
| `../work/n4-couverture/` | corpus, jeux d'évaluation, contrôles, modèle `q28-couverture.pt`, logs, copies JSON |
| `../work/n4-couverture/preregistrement.md` | copie intégrale horodatée de la section pré-enregistrée (`ac90f299…`) |

```bash
python3 tools/generer_consignes_couverture.py --sortie-dir work/n4-couverture
~/gpu-env/bin/python tools/tests/test_consignes_couverture.py        # 8 tests OK
PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py \
  --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur \
  --sortie work/n4-couverture/q28-couverture.pt
PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py \
  --modele work/n4-couverture/q28-couverture.pt --device cuda \
  --jeu tenus_repete=work/n4-couverture/eval_tenus_repete.jsonl \
  --jeu tenus_maj=work/n4-couverture/eval_tenus_maj.jsonl \
  --jeu tenus_min=work/n4-couverture/eval_tenus_min.jsonl \
  --jeu tenus_deux=work/n4-couverture/eval_tenus_deux.jsonl \
  --jeu tenus_parentheses=work/n4-couverture/eval_tenus_parentheses.jsonl \
  --jeu tenus_guillemets=work/n4-couverture/eval_tenus_guillemets.jsonl \
  --jeu tenus_crochets=work/n4-couverture/eval_tenus_crochets.jsonl \
  --jeu tenus_trois_fois=work/n4-couverture/eval_tenus_trois_fois.jsonl \
  --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl \
  --jeu vus_canonique=work/n4-couverture/eval_vus_canonique.jsonl \
  --jeu controle_aleatoire=work/n4-couverture/controle_aleatoire.jsonl \
  --jeu controle_sans_regle=work/n4-couverture/controle_sans_regle.jsonl \
  --jeu controle_permute=work/n4-couverture/controle_permute.jsonl \
  --jeu controle_inversion_casse=work/n4-couverture/controle_inversion_casse.jsonl \
  --sortie work/n4-couverture/eval_q28-couverture.json
PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py \
  --modele work/nuit-26-11/q28.pt --device cuda \
  --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl \
  --sortie work/n4-couverture/eval_base_q28.json
```

Aucun fichier existant n'a été modifié, aucun commit ni `git add` n'a été fait, et les
checkpoints existants (`work/nuit-26-11/q28.pt`, `work/n4-sft-142m/*`) n'ont pas été touchés.
