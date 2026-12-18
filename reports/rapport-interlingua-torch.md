# T-1 — baseline PyTorch GPU pour C4 Interlingua

**Ligne de roadmap** : C4 (baseline PyTorch, complément C4c). **Dispositif** : `tools/interactions/modele_torch_interlingua.py`,
tests `tools/tests/interactions/test_modele_torch_interlingua.py`, chiffres `reports/interlingua-torch.json`.
Aucun fichier existant modifié, aucun commit. Porte `tools/porte-interlingua.sh` non modifiée.

## Dispositif

- **PyTorch** : `2.16.0+cu132`, CUDA `13.2`, `torch.cuda.is_available() == True`, **device utilisé
  `cuda`**, GPU `Quadro RTX 5000` (2 devices détectés, 16,7 Go). Fallback CPU automatique si CUDA
  est absent (`resoudre_device`), graines Python/torch/CUDA fixées à chaque entraînement.
- **Modèle** : petit MLP PyTorch à 1 couche cachée ReLU (`hidden=16`) ou linéaire, Adam pleine
  batch, L2 `1e-4`, early stopping dev (40 époques max, patience 12). Paramètres max observés :
  encodeur C3 1 011, encodeur C3c 1 203, encodeur C3d réel 18 819, interpréteur 988,
  politique 1 941.
- **Features neutres** : sac de mots via `formats.lire` -> `features_texte/aplatir`, filtres A1
  conservés ; jamais de méta-format ni de label. Corpus : C3 (`corpus_semantique`, 60×6, 5 folds),
  C3c (`corpus_semantique_bruite`, 60×6), C3d (`corpus_reel`, 90×6, 3 folds, sources locales),
  `exemples_actions_stratifies()` (84 ex., 28/28/28), `traces_interaction(60)` (5 familles/6 actes).
- **API** : `resoudre_device`, `decrire_device`, `graine_tout`, `ModeleTorch`,
  `EncodeurSemantiqueTorch`, `InterpreteurActionTorch`, `PolitiqueInteractionTorch`,
  `projeter`/`decoder`, `evaluer_encodeur`, `evaluer_encodeur_bruite`, `evaluer_encodeur_reel`,
  `evaluer_interpreteur_stratifie`, `evaluer_politique`, `evaluer_decodeur`,
  `mesurer(seeds=..., n=..., n_traces=..., n_reel=..., device=...)`, `_json_strict`, `main`.
  CLI : `python3 -m tools.interactions.modele_torch_interlingua --mesure [JSON]`.

## Chiffres A/B (3 seeds)

| Tâche | Mesure | Classique / NB | Numpy C4c | Torch | Delta torch − numpy |
|---|---|---|---|---|---|
| Encodeur C3 propre (5 folds, 60×6) | test | NB 1,0 | 1,0 | 1,0 | 0,0 |
| Encodeur C3c bruité (propre → bruité) | test | NB 1,0 → 1,0 | 1,0 → 1,0 | 1,0 → 1,0 | 0,0 ; chute 0,0 |
| Encodeur C3d réel (3 folds, 90×6) | propre | NB 0,863 | 0,7704 | 0,8 | +0,0296 |
| Encodeur C3d réel | bruité | NB 0,863 | 0,7704 | 0,8 | +0,0296 |
| Décodeur symbolique (60×6) | fidélité | 360/360 = 1,0 | baseline symbolique | aucune prétention neuronale | — |
| Interpréteur stratifié — capacité (3) | test | `actions.interpreter` 1,0 | 1,0 | 1,0 | 0,0 |
| Interpréteur stratifié — action sémantique (9) | test | 1,0 | 0,7857 | 0,7619 | −0,0238 |
| Interpréteur stratifié — action canonique (12) | test | non équivalent (9 labels) | 0,6071 | 0,7024 | +0,0953 |
| Politique 60 traces — famille (5, 40/20) | test | majoritaire 0,2 ; NB 0,7 | 0,7 | 0,65 | −0,05 |
| Politique 60 traces — acte final (3) | test | majoritaire 0,6 ; NB 0,55 | 0,7 | 0,7167 | +0,0167 |

- **Encodeur** : invariance 6 formats = 1,0 en C3 et C3d réel ; sur C3/C3c plafond 1,0 commun aux
  trois approches (corpus jouet à vocabulaire fermé) ; seul C3d réel discrimine : NB 0,863 >
  torch 0,8 > numpy 0,7704. Torch bat numpy (+0,0296) mais reste sous NB (−0,0629).
- **Interpréteur** : capacité 1,0 pour les trois ; action sémantique torch 0,7619 < classique 1,0
  (négatif net, −0,2381) et légèrement sous numpy (2 refus/28 en moyenne) ; action canonique 12
  classes torch 0,7024 > numpy 0,6071. Fuite 0, splits 28/28/28.
- **Politique** : famille torch 0,65 = −0,05 vs NB/numpy (négatif honnête), +0,45 vs majoritaire ;
  acte final torch 0,7167 > NB 0,55 et majoritaire 0,6 (+0,1167), +0,0167 vs numpy. Rejeu
  identique et rejeu altéré différent vrais.
- **Décodeur** : baseline symbolique `formats.rendre`, fidélité 360/360, déterminisme vrai ;
  **pas de décodeur appris**.

## Contrôles négatifs

- Fuite train/dev/test = 0 (encodeur C3/C3c/C3d, interpréteur stratifié, politique temporel).
- Étiquettes permutées : encodeur C3 0,0 (chute 1,0) ; encodeur C3c 0,0 (chute 1,0) ; encodeur
  C3d 0,1222 (chute 0,6778) ; interpréteur capacité 0,0, action sémantique 0,0, action 12 0,1905
  (chute 0,5119) ; politique famille 0,0 (chute 0,65), acte final 0,2 (chute 0,5167).
- Corpus permuté (encodeur C3) : 0,3111 (chute 0,6889).
- Invariance 6 formats = 1,0 (C3 et C3d) ; `gold_conserve` vrai sur C3c.
- `PORT_NON_ENTRAINE` : encodeur, interpréteur, politique.
- `HORS_DOMAINE` : surface corrompue/hors domaine, action inconnue `voler case:0`, événement
  inconnu, seuil d'abstention forcé (encodeur, interpréteur stratifié, politique).
- Aucun accès aux labels par feature (`labels_absents_features` vrai) ; déterminisme vrai
  (encodeur C3, C3c, C3d) ; JSON strict `allow_nan=False`, relu sans NaN.

## Temps mesurés

- `mesurer(seeds=(0,1,2), n=60, n_traces=60, n_reel=90)` : **33,6838 s** au total (device `cuda`),
  dont encodeur 10,4353 s, bruité 5,826 s, réel 11,3477 s, interpréteur 3,2679 s, politique
  1,9599 s ; mesure modèle : **fit moyen 115,146 ms**, **inférence moyenne 1,663 ms** (5 répétitions,
  synchronisation `torch.cuda.synchronize`).
- Tests `test_modele_torch_interlingua` : **8/8 OK en 14,07 s** (< 25 s ; CUDA disponible, test GPU
  nommé, fallback CPU vérifié). Aucune écriture des tests dans `reports/` (tmpdir uniquement).
- Porte `bash tools/porte-interlingua.sh` : **verte**, 95 tests, 14,42 s (porte non modifiée,
  n'inclut pas le nouveau test).

## Limites

- **torch externe non déclaré** dans `pyproject.toml` (`dependencies = []`) : installation non
  verrouillée par le dépôt.
- Corpus C3/C3c synthétiques jouets à vocabulaire fermé (plafond 1,0 non transférable en langue
  libre) ; C3d réel limité à 90 extraits locaux, 3 classes, sources locales.
- MLP/linéaire sur sac de mots seulement : pas de transformer, pas de tokenisation apprise, pas
  de tête **DRVM/B13/T15** ni de gold humain.
- **CR/CUDA** : dépend de la machine (fallback CPU automatique) ; temps mesurés sur un seul GPU
  `cuda`, pas de multi-GPU ni de comparaison CR.
- Décodeur symbolique `formats.rendre` : aucun apprentissage, aucune généralisation hors documents.
- Abstention/refus dépendants du seuil 0,55 et de la couverture vocabulaire.

## Ce qui pourrait être faux

- Sur C3/C3c, le plafond 1,0 masque les différences ; seul C3d réel les discrimine.
- Le classement torch/numpy/NB sur C3d peut changer avec les hyperparamètres (hidden, epochs,
  lr, weight decay, patience dev) ; ici petits modèles à 40 époques max.
- Les contrôles négatifs sur 28 exemples test (interpréteur) ou 20 traces (politique) ont une
  variance d'échantillonnage élevée.
- Le déterminisme CUDA n'est vérifié que sur ce device/driver et ce petit modèle, pas sur des
  noyaux complexes non déterministes.
- Les temps GPU incluent la synchronisation et dépendent de la charge de la machine.
- Sur C3d réel, les surfaces formatées et la normalisation `formats.lire` peuvent favoriser NB
  (features de mots) ; un autre découpage de folds changerait les écarts.
