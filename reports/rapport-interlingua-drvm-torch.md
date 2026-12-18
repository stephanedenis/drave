# T-2 — DRVM réel en torch : parité, features profondes et tête entraînée (A/B négatif vs classique)

> **Ligne de roadmap** : I3.1 (natifs / DRVM) · **Date** : 2026-12-16 · **Verdict** :
> ⚠️ **négatif écrit** — le forward DRVM torch est **en parité** avec numpy (écart max
> **1,7166e-05**, tolérance 1e-3) et ses features profondes battent les top-5 logits
> (**0,5852 vs 0,3296**), mais la **tête torch DRVM perd face au Naïve Bayes classique**
> (**0,5852 vs 0,8000**, écart −0,2148) sur le corpus réel C3d ; **le classique reste**.

## Dispositif

- **Modèle** : `work/n2h/base-propre.drvm` — 47 278 428 o (payload 47 259 168 o),
  **11 814 792 paramètres**, 19 blocs, 126 tenseurs, d_model 224, 6 blocs, 4 têtes,
  8 experts top-2, fenêtre 256, vocabulaire bytes 256 (`kind` drave-n0).
- **Moteur** : `tools/interactions/tete_drvm_torch.py`, passe avant torch f32
  (CPU/GPU ; ici **CUDA**, Quadro RTX 5000, torch 2.16.0+cu132, TF32 désactivé),
  sémantique copiée de `tools/drvm_infere.py` (`_bloc`, `_ffn`, `_ln`, pont, pensée, tête).
- **Parité** : 3 prompts réels, comparaison des logits à `drvm_infere.logits` :
  | prompt | octets | écart max logits | argmax dernier identique |
  |---|---:|---:|---|
  | `La France est un pays` | 21 | 1,5259e-05 | oui |
  | `Bonjour le monde, ceci est un petit texte de test pour la classe.` | 65 | 1,3351e-05 | oui |
  | `l'interlingua projette un corps canonique sans flottant dans six formats de surface` | 83 | 1,7166e-05 | oui |
- **Features profondes** : états cachés après le **pont** (après bloc 2), après les
  **blocs** (h0, bloc 5) et après la **pensée** (2 pas de tanh) ; pooling `last` /
  `mean` / `max` → **3 × 3 × 224 = 2016** dimensions. Textes **tronqués à 256 octets**
  (début). Cache mémoire texte→features (898 réutilisations inter-seeds/folds).
- **Tête** : hors DRVM, attachée en aval ; `TeteTorch` MLP 1 couche cachée (32, ReLU)
  et linéaire, AdamW (wd 1e-2), arrêt anticipé sur dev, standardisation apprise sur
  train seul. Comparée à un **Naïve Bayes classique** (comptages de mots sur le même
  texte) et aux **top-5 logits + tête linéaire numpy** (comme i09).
- **Corpus** : C3d réel `corpus_reel_interlingua.corpus_reel(n=90, seed)` — 3 classes
  (`litterature`, `theorie-methode`, `technique-implantation`), 3 folds ; pour chaque
  fold, test = fold, train/dev disjoints stratifiés (`45 train / 15 dev / 30 test` en
  moyenne sur les 3 folds) ; **3 seeds (0,1,2)** → 270 évaluations test cumulées.
- **Coût** : **182 appels forward** features (+3 parité), **10,69 s** au total sur CUDA
  (chargement 0,46 s, features 2,25 s, entraînement 4,88 s) ; 47,3 Mo, 11,8 M params.

## A/B (exactitude moyenne train / dev / test, 3 seeds)

| méthode | train | dev | test moyen | test min–max | verdict |
|---|---:|---:|---:|---:|---|
| **Naïve Bayes classique** | 1,0000 | 0,8000 | **0,8000** | 0,7778–0,8333 | référence |
| top-5 logits + tête numpy linéaire | 0,5062 | 0,2741 | 0,3296 | 0,2778–0,4111 | ~hasard (0,333) |
| **DRVM profond + tête torch MLP** | 0,9383 | 0,5704 | **0,5852** | 0,5444–0,6556 | perd vs classique |
| DRVM profond + tête torch linéaire | 0,9408 | 0,5111 | 0,5741 | 0,5222–0,6333 | perd vs classique |

Lecture : les features profondes du DRVM apportent **+0,2556** sur les top-5 logits
(0,5852 vs 0,3296), mais restent **−0,2148** sous le classique (0,5852 vs 0,8000) ;
le train (0,94) surpasse nettement le test (0,59) → surapprentissage avec 45 exemples
et 2016 dimensions. La règle « le neuronal ne remplace le classique que s'il le bat »
s'applique : **négatif écrit, classique conservé**.

## Contrôles négatifs

| contrôle (tête profonde MLP, test moyen) | valeur | attendu | ok |
|---|---:|---|---|
| fuite ids / textes entre splits | **0 / 0** | 0 | oui |
| étiquettes permutées (train) | 0,2889 (max 0,30) ; chute 0,2963 | chute | oui |
| features permutées entre documents | 0,3222 | chute | oui |
| bruit gaussien fort (σ=4) sur features standardisées | 0,3593 | chute | oui |
| features aléatoires sans information (sans label) | 0,3370 | ~hasard | oui |
| refus `PORT_NON_ENTRAINE` (port non entraîné) | levé | levé | oui |
| refus `HORS_DOMAINE` (classe hors domaine) | levé | levé | oui |

Les contrôles « bruit/permutation des features » simulent la destruction des poids DRVM
sans réinitialiser le modèle ; les quatre contrôles retombent au voisinage du hasard (1/3).

## Limites nommées

- **Modèle** : `base-propre.drvm` 11,8 M params / bytes / 6 blocs / fenêtre 256 ; le
  corps 142 M / bytes n'est pas testé ici, pas de tokenizer sous-mot.
- **Features poolées** : 3 étages × 3 pools, l'information par position est résumée ;
  texte tronqué au **début** des 256 octets (fin ignorée).
- **Tête hors structure DRVM** : poids torch ajustés en aval, pas écrits dans le
  conteneur natif ; **pas de B13/T15**, pas de route, pas de gold RSN.
- **Corpus** : C3d réel borné (90 docs, 3 classes, sources locales) ou repli jouet C3c ;
  splits petits (45/15/30), classes lexicalement séparées ; une seule sonde classique
  (Naïve Bayes) testée.
- **« Poids aléatoires DRVM »** : simulé par bruit/permutation des features, pas par
  réinitialisation des tenseurs du DRVM.

## Ce qui pourrait être faux

- La parité n'a été mesurée que sur **3 prompts courts** (<256 octets) : les contextes
  longs avec glissement de fenêtre (`pos_debut > 0`) ne sont pas comparés ici.
- **Surapprentissage** : 2016 dimensions pour 45 exemples d'entraînement ; l'arrêt
  anticipé sur 15 exemples de dev est bruité, l'estimation test peut varier.
- Le corpus réel provient de sources bornées (30 documents par classe) : la difficulté
  lexicale est celle de ces extraits, pas du français général.
- Le contrôle bruit σ=4 ne teste pas un DRVM non entraîné réel ; l'effet mesuré est
  celui de la tête sur des features détruites.
- Le refus `HORS_DOMAINE` porte sur le domaine déclaré de classes, pas sur la détection
  d'un texte hors sujet.
- **Coût** : 10,7 s ici grâce au cache GPU ; sans CUDA, le temps peut approcher ou
  dépasser 60 s (182 forward + 15 entraînements par seed/fold).

## API et reproduction

```python
from tools.interactions import tete_drvm_torch as T
m = T.ModeleDRVMTorch.charger("work/n2h/base-propre.drvm", device="cuda")  # ou "cpu"
prof, top5 = m.features_et_top5("texte", fenetre=256)  # 2016 + 11 dimensions
r = T.mesurer("work/n2h/base-propre.drvm", "auto", seeds=(0, 1, 2), n=90)
```

```bash
python3 -m unittest tools.tests.interactions.test_tete_drvm_torch -v
python3 -m tools.interactions.tete_drvm_torch --parite-seule --device cuda
python3 -m tools.interactions.tete_drvm_torch --mesure reports/interlingua-drvm-torch.json
bash tools/porte-interlingua.sh
```

## Fichiers

- [`tools/interactions/tete_drvm_torch.py`](../tools/interactions/tete_drvm_torch.py) — forward torch, parité, features poolées, têtes MLP/linéaire, port typé et refus, banc A/B.
- [`tools/tests/interactions/test_tete_drvm_torch.py`](../tools/tests/interactions/test_tete_drvm_torch.py) — 6 tests (mini DRVM, parité réelle CPU), sans écriture dans `reports/`.
- [`reports/interlingua-drvm-torch.json`](interlingua-drvm-torch.json) — mesure complète (parité, A/B par seed/fold, contrôles, coût).
