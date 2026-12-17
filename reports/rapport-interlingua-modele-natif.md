# C4 — baseline modèle natif sur l'interlingua

**Verdict court** : encodeur 1,0 (égalité avec Naïve Bayes, plafond du corpus jouet) ; décodeur
symbolique 360/360 fidèle ; interpréteur d'action **négatif structurel** (0,0 vs 1,0 classique) ;
politique **négatif face à Naïve Bayes** (0,5 vs 0,6, majoritaire 0,2). Tous les contrôles
négatifs passent. JSON : `reports/interlingua-modele-natif.json`.

## Dispositif

- Module : `tools/interactions/modele_interlingua.py` (numpy, régression softmax linéaire,
  Adam pleine batch, L2, arrêt anticipé dev, déterministe).
- Features **neutres** : sac de mots `sondes.features_texte(aplatir(corps))` ; jamais de
  méta-format, jamais de label. Pour l'encodeur : `formats.lire(surface, format)` → corps →
  features. Pour les actions : tokens bruts de la surface. Pour la politique : tokens du
  premier événement (surface ou candidats).
- CLI : `python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json`
  (`mesurer(seeds=(0,1,2))` par défaut ; mesure en 2,32 s).

## Chiffres A/B

| Bloc | Mesure | Classique | Numpy natif | Delta |
|---|---|---|---|---|
| Encodeur (3 seeds, 5 folds C3 disjoints) | test | NB 1,0 | 1,0 (train 1,0, dev 1,0) | 0,0 |
| Encodeur | invariance 6 formats | — | 1,0 | — |
| Décodeur (60 docs × 6 formats) | fidélité | symbolique 360/360 = 1,0 | aucune prétention neuronale | — |
| Interpréteur actions (12×3, train 24 / test 6, 2 seeds) | test | `actions.interpreter` 1,0 | 0,0 (6/6 refus HORS_DOMAINE) | −1,0 |
| Politique traces (n=30, temporel 20/10, 2 seeds) | test | majoritaire 0,2 ; NB 0,6 | 0,5 (4 refus/10) | −0,1 vs NB |

- **Encodeur** : `EncodeurSemantique.fit/encode`, confiance moyenne 0,986, seuil d'abstention 0,55,
  couverture min 0,5 ; 3 seeds : test 1,0 ; invariance 1,0 ; déterminisme 2 fits identiques.
  A/B honnête : égalité parfaite (corpus fermé, le corps neutre suffit déjà à NB).
- **Décodeur** : `projeter(objet, format)` / `decoder`, baseline symbolique `formats.rendre` sur
  le corps neutre de l'objet ; fidélité 6/6 par format (console-texte, html, json-rsn, markdown,
  xml, csv), déterminisme vrai ; objet invalide refusé. Ce n'est **pas** un décodeur appris.
- **Interpréteur** : `InterpreteurAction.fit/interpreter`. Split C3 disjoint par action :
  train sur capacités `maths.calculer`, `morpion.jouer`, test sur `traduction.traduire` jamais
  vue → 0,0 attendu et écrit comme négatif structurel, le classique gagne 1,0.
- **Politique** : `PolitiqueInteraction.fit/predire_acte`. Split temporel 20/10 ; rejeu
  identique et altéré différent vrais. Numpy 0,5 < NB 0,6 ; exécution et annulation partagent
  le même premier événement (confusion irréductible), 4 refus/10 (dont surface `{` sans token).

## Contrôles négatifs

- Fuite train/dev/test = 0 (encodeur) ; split temporel disjoint (politique) ; splits actions
  disjoints par action.
- Étiquettes permutées cycliquement : test encodeur 0,0 (chute 1,0) ; corpus permuté 0,3444
  (chute 0,6556) ; politique permutée 0,1.
- Modèle non entraîné : `PORT_NON_ENTRAINE` (encodeur, interpréteur, politique).
- Surface corrompue (`xml` tronqué) / hors domaine / action inconnue (`voler case:0`) /
  événement inconnu : `HORS_DOMAINE` ; seuil d'abstention forcé → `HORS_DOMAINE`.
- Aucun accès aux labels par feature : les features égalent exactement le sac de mots de
  l'entrée et ne contiennent ni classe ni capacité gold.
- JSON strict `allow_nan=False` relu sans NaN.

## Limites et ce qui pourrait être faux

- `torch` absent : modèle numpy softmax linéaire seulement, pas de MLP profond ni de transformer ;
  l'« encodeur sémantique » est en réalité `formats.lire` classique + classifieur de sac de mots.
- Corpus jouet synthétique (vocabulaire fermé, 3 classes, 12 actions, 30 traces) : le plafond
  1,0 de l'encodeur ne prouve rien en langue libre ; NB et numpy sont à égalité.
- Décodeur symbolique baseline `formats.rendre` rebaptisé « décodeur » : aucune apprentissage,
  aucune généralisation hors documents valides.
- Négatif interpréteur structurel dû au split par action (capacité test jamais vue) : ne mesure
  pas la qualité d'un modèle qui verrait d'autres exemples de la capacité.
- Politique très petite (20 train / 10 test) et features du seul premier événement ; les 4 refus
  et la confusion exécution/annulation peuvent changer avec un autre tirage de traces.
- Pas de tête DRVM/B13-T15, pas de gold humain ; les résultats peuvent être faux dès que le
  corpus, le seuil d'abstention ou le vocabulaire changent.
