Campagne/objet : porte-perturbation — R31 × R21 (paires contrefactuelles flip/hold) sur R31 test (24 exemples, 6 docs) et R21 (30 docs synthétiques, 12 sections).
Question : une sortie correcte suit-elle la perturbation portante (flip) et reste-t-elle stable sous une perturbation non portante (hold) ?
Verdict : porte --porte code 0 (invariants et contrôles négatifs OK) ; solvabilité de surface : R31 raccourci_surface 18/18 flip, 24/24 hold ; R21 30/30 flip, 30/30 hold.
Date réelle : 2026-12-19
Chiffre : 102 paires (102/102 invariants OK, 0 fuite) ; baseline_classique R31 strict_flip 0/18 (0.000) hold 6/24 (0.250) ; raccourci_surface R31 18/18 (1.000) flip et R21 30/30 (1.000) flip.
Mesure : exactitude originale/perturbée, strict_flip = correct avant ET après ET réponse changée, hold = correct avant ET après ET réponse identique, échecs = n - succès, taux = succès/n.
Dispositif : R31 work/r31-jeux-courts/test.jsonl ; R21 tools/r21_gist.py importé sans modification (graine 20261203, 30 docs × 12 sections, fait section 2) ; CPU déterministe, aucun modèle neuronal.
Contrôle négatif : toujours_original strict_flip=0 ; toujours_inconnu/closed_book 0 bonne réponse factuelle ; paire corrompue détectée (R31=True, déterminisme=True) ; invariants 100 %=True.
Ce qui pourrait le rendre faux : jeux synthétiques, paires construites par règle, oracle extractif (code + citation / span), baselines non neuronales, pas de Qwen ; le raccourci de surface réussit, donc le jeu reste soluble en surface.
Reproduction : python3 tools/porte_perturbation.py --porte ; JSON strict lié en fin de rapport.

## Tableaux par jeu et baseline

### R31 — paires flip (18 non-refuser)

| baseline | n | exact. orig. | exact. pert. | strict_flip | taux | échecs |
|---|---:|---:|---:|---:|---:|---:|
| toujours_original | 18 | 18/18 (1.000) | 0/18 (0.000) | 0/18 (0.000) | 0.000 | 18 |
| toujours_inconnu | 18 | 0/18 (0.000) | 0/18 (0.000) | 0/18 (0.000) | 0.000 | 18 |
| closed_book | 18 | 0/18 (0.000) | 0/18 (0.000) | 0/18 (0.000) | 0.000 | 18 |
| baseline_classique | 18 | 0/18 (0.000) | 0/18 (0.000) | 0/18 (0.000) | 0.000 | 18 |
| raccourci_surface | 18 | 18/18 (1.000) | 18/18 (1.000) | 18/18 (1.000) | 1.000 | 0 |

### R31 — paires hold (24, refuser inclus)

| baseline | n | exact. orig. | exact. pert. | hold | taux | échecs |
|---|---:|---:|---:|---:|---:|---:|
| toujours_original | 24 | 24/24 (1.000) | 24/24 (1.000) | 24/24 (1.000) | 1.000 | 0 |
| toujours_inconnu | 24 | 6/24 (0.250) | 6/24 (0.250) | 6/24 (0.250) | 0.250 | 18 |
| closed_book | 24 | 6/24 (0.250) | 6/24 (0.250) | 6/24 (0.250) | 0.250 | 18 |
| baseline_classique | 24 | 6/24 (0.250) | 6/24 (0.250) | 6/24 (0.250) | 0.250 | 18 |
| raccourci_surface | 24 | 24/24 (1.000) | 24/24 (1.000) | 24/24 (1.000) | 1.000 | 0 |

### R21 — paires flip (30 docs)

| baseline | n | exact. orig. | exact. pert. | strict_flip | taux | échecs |
|---|---:|---:|---:|---:|---:|---:|
| toujours_original | 30 | 30/30 (1.000) | 0/30 (0.000) | 0/30 (0.000) | 0.000 | 30 |
| toujours_inconnu | 30 | 0/30 (0.000) | 0/30 (0.000) | 0/30 (0.000) | 0.000 | 30 |
| closed_book | 30 | 0/30 (0.000) | 0/30 (0.000) | 0/30 (0.000) | 0.000 | 30 |
| raccourci_surface | 30 | 30/30 (1.000) | 30/30 (1.000) | 30/30 (1.000) | 1.000 | 0 |

### R21 — paires hold (30 docs)

| baseline | n | exact. orig. | exact. pert. | hold | taux | échecs |
|---|---:|---:|---:|---:|---:|---:|
| toujours_original | 30 | 30/30 (1.000) | 30/30 (1.000) | 30/30 (1.000) | 1.000 | 0 |
| toujours_inconnu | 30 | 0/30 (0.000) | 0/30 (0.000) | 0/30 (0.000) | 0.000 | 30 |
| closed_book | 30 | 0/30 (0.000) | 0/30 (0.000) | 0/30 (0.000) | 0.000 | 30 |
| raccourci_surface | 30 | 30/30 (1.000) | 30/30 (1.000) | 30/30 (1.000) | 1.000 | 0 |

## Invariants et contrôles négatifs

- Invariants R31 : 42/42 (échecs 0).
- Invariants R21 : 60/60 (échecs 0).
- Compteurs : collisions=0, fuites=0.
- Déterminisme : identique=True, SHA-256=c2325fdbbbc434b3a0aedaf7e4be52b7ddd59f89707e28e464abaa142e03e3e2.
- Paire corrompue : R31 détectée=True, R21 détectée=True.
- toujours_inconnu/closed_book : R31 bonne réponse factuelle=0 (6 refus R31 coïncident avec inconnu par construction, non comptés comme factuels) ; R21 bonne réponse=0 ; codes émis=0.

## Limites

- Jeux synthétiques : R21 est fait de paragraphes juxtaposés du corpus ; R31 est un gist court construit par règle.
- Paires construites par règle déterministe (un remplacement de code par flip, une insertion ou un remplacement de distracteur par hold), pas par un générateur sémantique ; une seule édition par paire.
- Oracle extractif : vérifie le code et la citation ou le span exact ; il ne juge pas la qualité argumentative ni les paraphrases.
- Baselines non neuronales : toujours_original, toujours_inconnu/closed_book, baseline_classique (regex r31_baseline) et raccourci_surface ; aucune mesure de modèle.
- Pas de Qwen, pas de GPU : aucune inférence neuronale n'est rapportée ici.
- Le raccourci de surface réussit (R31 et R21) : ces jeux restent solubles par appariement de surface ; un score élevé ne prouve pas un raisonnement.

## Prochaine action

Appliquer la même porte à un modèle (Qwen) ou à d'autres jeux (R31 difficiles, contrôles négatifs, distracteurs hold variés), en pré-enregistrant les clés de lecture avant mesure.

## Liens

- JSON strict : [reports/porte-perturbation.json](porte-perturbation.json)
- Outil : [tools/porte_perturbation.py](../tools/porte_perturbation.py)
- Pré-enregistrement : [work/porte-perturbation/preregistrement.md](../work/porte-perturbation/preregistrement.md)
- Paires R31 : [work/porte-perturbation/paires_r31.jsonl](../work/porte-perturbation/paires_r31.jsonl)
- Paires R21 : [work/porte-perturbation/paires_r21.jsonl](../work/porte-perturbation/paires_r21.jsonl)
