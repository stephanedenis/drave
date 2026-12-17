# I09 / A301b — `drave-n0` : petit modèle numpy entraîné (MLP 1 couche cachée)

**Résultat mesuré** (JSON : [`reports/i09-drave-n0.json`](i09-drave-n0.json), section
`drave_n0` de `natif_multisurface.mesurer()`). `drave-n0` est un MLP numpy (1 couche cachée
tanh de taille 16 + softmax, init seedée, Adam plein lot déterministe, L2 = 1e-4, 250 epochs
max, arrêt anticipé sur dev avec restauration du meilleur poids). **Sans torch** ; le bloc
DRVM existant n'est pas modifié.

## Dispositif

- Corpus `documents_formats(12)`, split **disjoint et stratifié** : 8 documents train
  (indices 0–3, 6–9), 2 dev (4, 10), 2 test (5, 11). Fuite train/test = 0 surface, 0 corps,
  0 état ; documents disjoints vérifiés.
- **N1** surface → format (6 formats) : 48 train / 12 dev / 12 test (8 docs × 6).
  Classique = `formats.detecte`.
- **N2** corps → classe (2 classes) : 8 train / 2 dev / 2 test ; φ(RSN) = activation cachée
  (dim 16) calculée sur le **corps seul**. Classique = Naïve Bayes (`sondes.sonde`).
- **N3** état morpion → coup : 22 train / 6 dev / 6 test (34 états uniques dédupliqués sur 40
  positions). Classique = minimax exact (`morpion.decision`).

## Chiffres A/B (exactitude test ; détail recall dans le JSON)

| Port | n test | Classique | `drave-n0` MLP | Gagnant |
|---|---:|---:|---:|---|
| N1 format (6 formats) | 12 | 1.0000 | 1.0000 | classique (égalité, négatif écrit) |
| N2 classe (corps) | 2 | 1.0000 | 1.0000 | classique (égalité, négatif écrit) |
| N3 politique (morpion) | 6 | 1.0000 | 0.1667 | classique (négatif net) |

- `classique_gagne_partout = true` : **le MLP ne bat le classique nulle part**. Sur N1/N2 il
  l'égale (1,0 partout, recall macro 1,0) ; sur N3 il est à 0,1667 (≈ hasard 1/9 = 0,1111),
  le minimax reste à 1,0. Le négatif est écrit tel quel, sans maquillage.
- Déterminisme : 2 fits indépendants (même seed) → **mêmes prédictions** sur N1, N2 et N3
  (`determinisme.toutes = true`).
- φ invariant au format : **12/12 documents**, sur les **6 formats** (72 comparaisons) ;
  φ ne lit que le corps.
- Refus : `PORT_NON_ENTRAINE` (N1, N2, N3) et `HORS_DOMAINE` (N2 tâche, N3 action) :
  **5/5** vérifiés.

## Contrôles négatifs (chute mesurée)

- **N1** : modèle 1,0000 ; étiquettes permutées **0,2500** (hasard 0,1667, chute 0,75) ;
  corpus permuté (appariement features/étiquettes rompu) **0,1667** (chute 0,8333) ;
  unigramme majoritaire **0,1667**. La chute est nette.
- **N2** : modèle 1,0000 ; étiquettes permutées **0,0000** (chute 1,0) ; corpus permuté
  **0,5000** (= hasard 0,5, chute 0,5) ; unigramme **0,5000**.
- **N3** : modèle déjà au hasard (0,1667) ; permuté 0,3333 et unigramme 0,3333, corpus
  permuté 0,1667 (n = 6 : bruit d'échantillonnage, `chute_vs_modele` négatif ou nul). Aucune
  chute interprétable sur N3 puisque le modèle n'apprend rien : c'est un négatif assumé.

## Limites et ce qui pourrait être faux

- **torch absent** : entraînement numpy seulement, pas de modèle natif Rust ; tête `drave-n0`
  **hors DRVM** (bloc DRVM inchangé dans ce lot).
- **B13/T15 absents** : pas de mesure de budget/latence ni de comparaison aux lignes B13/T15.
- Échantillons de test très petits (N2 : 2 docs ; N3 : 6 positions) et un seul seed : les
  exactitudes 1,0 de N1/N2 sont fragiles. Le corpus N1/N2 est jouet et les marqueurs de
  format sont faciles à apprendre, ce qui explique l'égalité à 1,0 et rend l'A/B incapable
  de montrer une supériorité du MLP.
- φ est invariant **par construction** (seul le corps est passé) ; la mesure vérifie le
  contrat, pas une propriété émergente du modèle.
- L'arrêt anticipé N2 s'appuie sur 2 documents de dev : le poids restauré peut être
  arbitraire ; sur N3, 22 états train pour 9 classes de coups est très sous-déterminé.
- Les contrôles négatifs N1/N2 montrent que le pipeline capte bien l'appariement
  features/étiquettes ; ils ne prouvent pas la qualité du modèle hors corpus jouet.

## Vérification

`python3 -m unittest tools.tests.interactions.test_i09_drave_n0` (4 tests, ~2,6 s) ;
`python3 -m unittest tools.tests.interactions.test_natif_multisurface` ;
`bash tools/porte-natif-multisurface.sh`.
