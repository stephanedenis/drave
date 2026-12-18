# T-2 — DRVM réel en torch : parité, features natives renforcées, fine-tuning et tête entraînée

> **Ligne de roadmap** : I3.1 (natifs / DRVM) · **Date** : 2026-12-16 (mise à jour renforcée) ·
> **Verdict** : ⚠️ **négatif écrit** — le DRVM torch reste en **parité** avec numpy (écart max
> **1,7166e-05**, tolérance 1e-3). Les nouvelles features natives **améliorent** la tête DRVM
> (meilleure variante pure : pooling moyen 672 dims + MLP, **0,6296** ; +0,0444 vs 0,5852),
> et l'hybride DRVM+octets atteint **0,6407**, mais **le Naïve Bayes classique reste devant**
> (**0,8000**, écart −0,1704 pour la meilleure variante DRVM pure, −0,1593 pour l'hybride).
> Le fine-tuning de la dernière couche native (`pensée` + tête jointe) ne fait pas mieux
> (**0,5778**). **Le classique reste.**

## Dispositif

- **Modèle** : `work/n2h/base-propre.drvm` — 47 278 428 o (payload 47 259 168 o),
  **11 814 792 paramètres**, 19 blocs, 126 tenseurs, d_model 224, 6 blocs, 4 têtes,
  8 experts top-2, fenêtre 256, vocabulaire bytes 256 (`kind` drave-n0), têtes précoces
  natives `early_heads.0..2` (`early_blocks` 1, 3, 5).
- **Moteur** : `tools/interactions/tete_drvm_torch.py`, passe avant torch f32 (CPU/GPU ;
  ici **CUDA**, Quadro RTX 5000, torch 2.16.0+cu132, TF32 désactivé), sémantique copiée de
  `tools/drvm_infere.py` (`_bloc`, `_ffn`, `_ln`, pont, pensée, tête). Aucun changement de
  la sémantique du forward.
- **Parité** (aujourd'hui, mêmes 3 prompts réels) : comparaison des logits à
  `drvm_infere.logits` :

  | prompt | octets | écart max logits | argmax dernier identique |
  |---|---:|---:|---|
  | `La France est un pays` | 21 | 1,5259e-05 | oui |
  | `Bonjour le monde, ceci est un petit texte de test pour la classe.` | 65 | 1,3351e-05 | oui |
  | `l'interlingua projette un corps canonique sans flottant dans six formats de surface` | 83 | 1,7166e-05 | oui |

- **Features natives évaluées** (extraction unique par texte, cache mémoire, textes
  **tronqués à 256 octets**, 182 forwards pour 270 évaluations) :
  - `profond` — référence T-2 : 3 étages (pont, blocs, pensée) × `last/mean/max` = **2016** dims ;
  - `moyen` — pooling **moyen seul** des 3 étages = **672** dims (moins de variance) ;
  - `logits_stats` — **statistiques par position** des logits finaux (entropie moyenne/écart/type
    max, probabilité max moyenne/écart/max, longueur/256 = 7) + 6 stats par **tête précoce
    native** (entropie et proba max moyennes/écart/max × 3 têtes) = **25** dims ;
  - `early_prob` — probabilités moyennes par position des 3 têtes précoces = **768** dims ;
  - `moyen_octets` — hybride **672 + histogramme d'octets d'entrée (256)** = **928** dims
    (l'histogramme d'octets est l'entrée, pas une sortie cachée : référence hybride) ;
  - `finetune_pensee` — **fine-tuning de la dernière couche native** (`thought.weight/bias`,
    `thought_in.weight/bias`) + **tête linéaire jointe** 224→3 (pooling moyen masqué sur les
    positions), blocs/pont/`head_byte` **gelés**, AdamW lr 0,02 / wd 0,1, arrêt anticipé dev
    (patience 12, max 80 epochs), **101 475 paramètres entraînés** ; le modèle de base n'est
    jamais modifié en place.
  - Le pooling attentionnel appris et la convolution séquentielle n'ont pas été retenus
    (budget ≤ 60 s) ; les statistiques par position et le fine-tuning couvrent la piste
    séquentielle/logits.
- **Têtes** : hors DRVM, attachées en aval ; `TeteTorch` MLP 1 couche cachée (32, ReLU) et
  linéaire, AdamW (wd 1e-2), arrêt anticipé sur dev, standardisation apprise sur train seul.
  Comparées à un **Naïve Bayes classique** (comptages de mots sur le même texte) et aux
  **top-5 logits + tête linéaire numpy** (comme i09).
- **Corpus** : C3d réel `corpus_reel_interlingua.corpus_reel(n=90, seed)` — 3 classes
  (`litterature`, `theorie-methode`, `technique-implantation`), 3 folds ; pour chaque fold,
  test = fold, train/dev disjoints stratifiés (**45 train / 15 dev / 30 test** sur les 3 folds) ;
  **3 seeds (0,1,2)** → 270 évaluations test cumulées.
- **Coût total** : **14,24 s** sur CUDA (chargement 0,42 s, extraction 2,61 s, entraînement
  8,23 s dont fine-tuning 2,93 s, 182 appels forward features + 3 parité, 898 hits cache) ;
  47,3 Mo, 11,8 M params, tête de fine-tuning 101 475 params.

## A/B (exactitude moyenne train / dev / test, 3 seeds × 3 folds)

| méthode (features) | train | dev | test moyen | test min–max | delta vs NB | delta vs profond 0,5852 |
|---|---:|---:|---:|---:|---:|---:|
| **Naïve Bayes classique** | 1,0000 | 0,8000 | **0,8000** | 0,7778–0,8333 | — | +0,2148 |
| hybride DRVM moyen + octets (928) MLP | 0,8889 | 0,6444 | 0,6407 | 0,6000–0,6667 | −0,1593 | +0,0555 |
| **DRVM moyen (672) + MLP** | 0,8815 | 0,5926 | **0,6296** | 0,5889–0,6778 | −0,1704 | +0,0444 |
| DRVM moyen (672) + linéaire | 0,8518 | 0,6000 | 0,5852 | 0,5111–0,6889 | −0,2148 | 0,0000 |
| DRVM profond (2016) + MLP (réf. T-2) | 0,9383 | 0,5704 | 0,5852 | 0,5444–0,6556 | −0,2148 | 0,0000 |
| fine-tuning pensée + tête jointe | 0,8222 | 0,6148 | 0,5778 | 0,5333–0,6444 | −0,2222 | −0,0074 |
| DRVM profond (2016) + linéaire | 0,9408 | 0,5111 | 0,5741 | 0,5222–0,6333 | −0,2259 | −0,0111 |
| têtes précoces natives (768) + MLP | 0,8543 | 0,5259 | 0,5481 | 0,5222–0,5889 | −0,2519 | −0,0371 |
| stats logits/têtes précoces (25) + MLP | 0,6765 | 0,4593 | 0,4889 | 0,4445–0,5334 | −0,3111 | −0,0963 |
| top-5 logits + tête numpy linéaire | 0,5062 | 0,2741 | 0,3296 | 0,2778–0,4111 | −0,4704 | −0,2556 |

Lecture : réduire les 2016 dims au **pooling moyen (672)** apporte **+0,0444** sur le test
(0,6296 vs 0,5852) et réduit l'écart train–test (0,88 vs 0,94). Les **têtes précoces** et les
**stats de logits** apportent peu seules (0,5481 et 0,4889). L'**hybride avec l'histogramme
d'octets** monte à 0,6407 mais reste sous NB. Le **fine-tuning de la pensée** (101 475 params)
garde un train bas (0,8222) et un test 0,5778 : le corps gelé du DRVM ne se réadapte pas
assez sur 45 exemples, et le fine-tuning n'améliore pas la référence gelée. **Le classique
(0,8000) reste devant toutes les variantes DRVM ; négatif écrit.**

### Par seed (test moyen)

| seed | NB | profond MLP | moyen MLP | hybride octets | finetune pensée | top-5 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0,7889 | 0,5444 | 0,5889 | 0,6000 | 0,5333 | 0,4111 |
| 1 | 0,8333 | 0,6556 | 0,6778 | 0,6667 | 0,5556 | 0,2778 |
| 2 | 0,7778 | 0,5555 | 0,6222 | 0,6555 | 0,6444 | 0,3000 |

### Par fold (test, seeds agrégés ; détail complet par seed/fold dans le JSON)

| seed/fold | n tr/dev/te | NB | profond MLP | moyen MLP | hybride | finetune (epochs) |
|---|---|---:|---:|---:|---:|---:|
| 0/0 | 45/15/30 | 0,8333 | 0,5000 | 0,5333 | 0,6000 | 0,4000 (34) |
| 0/1 | 45/15/30 | 0,8000 | 0,6333 | 0,7000 | 0,6000 | 0,5667 (32) |
| 0/2 | 45/15/30 | 0,7333 | 0,5000 | 0,5333 | 0,6000 | 0,6333 (36) |
| 1/0 | 45/15/30 | 0,8000 | 0,6000 | 0,6333 | 0,6667 | 0,5667 (18) |
| 1/1 | 45/15/30 | 0,7667 | 0,5667 | 0,6333 | 0,6667 | 0,5000 (23) |
| 1/2 | 45/15/30 | 0,9333 | 0,8000 | 0,7667 | 0,6667 | 0,6000 (18) |
| 2/0 | 45/15/30 | 0,7667 | 0,6333 | 0,6667 | 0,5333 | 0,6000 (37) |
| 2/1 | 45/15/30 | 0,8667 | 0,5333 | 0,5333 | 0,6000 | 0,6333 (36) |
| 2/2 | 45/15/30 | 0,7000 | 0,5000 | 0,6667 | 0,8333 | 0,7000 (26) |

## Contrôles négatifs

| contrôle (variante primaire `drvm_moyen_tete_torch_mlp`, test moyen) | valeur | attendu | ok |
|---|---:|---|---|
| fuite ids / textes entre splits | **0 / 0** | 0 | oui |
| étiquettes permutées (train) | 0,2630 (max 0,30) ; chute 0,3666 | chute | oui |
| features permutées entre documents | 0,2926 | chute | oui |
| bruit gaussien fort (σ=4) sur features standardisées | 0,4667 | chute | oui |
| features aléatoires sans information (sans label) | 0,3185 | ~hasard | oui |
| fine-tuning : étiquettes permutées (train) | 0,3333 (vs 0,5778) ; chute | chute | oui |
| refus `PORT_NON_ENTRAINE` (port non entraîné) | levé | levé | oui |
| refus `HORS_DOMAINE` (classe hors domaine) | levé | levé | oui |
| JSON strict (aucun NaN/Infinity, `_ecrire_json_strict`) | validé | strict | oui |
| tests sans écriture dans `reports/` (tmpdir uniquement) | validé | tmpdir | oui |

Les contrôles « bruit/permutation des features » simulent la destruction des poids DRVM
sans réinitialiser le modèle ; les quatre contrôles retombent au voisinage du hasard (1/3),
et le contrôle par étiquettes permutées du fine-tuning aussi (0,3333).

## Limites nommées

- **Modèle** : `base-propre.drvm` 11,8 M params / bytes / 6 blocs / fenêtre 256 ; le corps
  142 M / bytes n'est pas testé ici, pas de tokenizer sous-mot.
- **Features** : pooling moyen / last / max des trois étages, stats positionnelles et
  têtes précoces ; pas de pooling attentionnel appris ni de convolution séquentielle.
- **Troncature** : textes tronqués au **début** des 256 octets (les documents C3d font
  jusqu'à 487 octets) : la fin est ignorée, ce qui pénalise le DRVM face à NB qui lit tout.
- **Tête hors structure DRVM** : poids torch ajustés en aval, pas écrits dans le conteneur
  natif ; le fine-tuning ne touche que la **pensée** (dernière couche) + tête jointe, blocs,
  pont et `head_byte` gelés ; pas de LoRA sur les blocs, pas de B13/T15, pas de route, pas
  de gold RSN.
- **Corpus** : C3d réel borné (90 docs, 3 classes, sources locales) ou repli jouet C3c ;
  splits petits (45/15/30) → **significativité limitée (N=90, 3 folds, 3 seeds)** ; une
  seule sonde classique (Naïve Bayes) testée.
- **Hybride** : `drvm_moyen_octets` utilise l'histogramme d'octets d'entrée (pas un état
  caché du DRVM) ; c'est une référence hybride, pas une variante DRVM pure.
- **« Poids aléatoires DRVM »** : simulé par bruit/permutation des features, pas par
  réinitialisation des tenseurs du DRVM.

## Ce qui pourrait être faux

- La parité n'a été mesurée que sur **3 prompts courts** (<256 octets) : les contextes longs
  avec glissement de fenêtre (`pos_debut > 0`) ne sont pas comparés ici.
- La « meilleure variante » est sélectionnée en regardant le test (3 seeds × 3 folds) : biais
  de sélection optimiste possible ; les contrôles portent sur la variante primaire moyenne.
- **Surapprentissage / bruit d'estimation** : arrêt anticipé sur 15 documents de dev et test
  de 30 documents par fold ; l'écart entre seeds est notable (moyen MLP : 0,5889 à 0,6778 ;
  un fold atteint 0,8333 pour l'hybride, un autre 0,5333).
- L'association `early_heads.j` au bloc `early_blocks[j]` (indices 0-based 1, 3, 5) est
  supposée faute de sémantique documentée dans le moteur numpy : les features précoces
  pourraient être légèrement décalées.
- Le corpus réel provient de sources bornées (30 documents par classe) : la difficulté
  lexicale est celle de ces extraits, pas du français général.
- Le contrôle bruit σ=4 ne teste pas un DRVM non entraîné réel ; l'effet mesuré est celui de
  la tête sur des features détruites.
- Le fine-tuning n'a pas été testé avec un entraînement plus long ou sur les blocs : son
  résultat (0,5778) borne seulement la variante « pensée + tête jointe » telle quelle.
- Le refus `HORS_DOMAINE` porte sur le domaine déclaré de classes, pas sur la détection
  d'un texte hors sujet.
- **Coût** : 14,24 s ici grâce au cache GPU ; sans CUDA, le temps peut dépasser 60 s
  (182 forwards + entraînements CPU du fine-tuning).

## API et reproduction

```python
from tools.interactions import tete_drvm_torch as T
m = T.ModeleDRVMTorch.charger("work/n2h/base-propre.drvm", device="cuda")  # ou "cpu"
prof, top5 = m.features_et_top5("texte", fenetre=256)   # 2016 + 11 dims (API historique)
d = m.features_etendues("texte", fenetre=256)           # profond, moyen, logits_stats,
                                                         # early_prob, byte_hist, h0, top5
ft = T.TetePenseeFineTune(m, n_classes=3, seed=0).fit(Htr, Ltr, ytr, Hdev, Ldev, ydev)
r = T.mesurer("work/n2h/base-propre.drvm", "auto", seeds=(0, 1, 2), n=90)
```

```bash
python3 -m unittest tools.tests.interactions.test_tete_drvm_torch -v
python3 -m tools.interactions.tete_drvm_torch --parite-seule --device cuda
python3 -m tools.interactions.tete_drvm_torch --mesure reports/interlingua-drvm-torch.json --device cuda
bash tools/porte-interlingua.sh
```

## Fichiers

- [`tools/interactions/tete_drvm_torch.py`](../tools/interactions/tete_drvm_torch.py) — forward torch, parité, features profondes étendues (`features_etendues`), têtes MLP/linéaire, fine-tuning `TetePenseeFineTune`, port typé et refus, banc A/B complet.
- [`tools/tests/interactions/test_tete_drvm_torch.py`](../tools/tests/interactions/test_tete_drvm_torch.py) — 9 tests (mini DRVM, parité réelle CPU, features étendues, fine-tuning + refus, JSON strict), sans écriture dans `reports/`.
- [`reports/interlingua-drvm-torch.json`](interlingua-drvm-torch.json) — mesure complète (parité, A/B par méthode/seed/fold, contrôles, coût, limites).
