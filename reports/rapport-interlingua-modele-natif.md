# C4c — baseline modèle natif Interlingua enrichie

**Verdict court** : encodeur robuste au bruit (propre 1,0 → bruité 1,0, chute 0,0, égalité NB) ;
interpréteur stratifié : capacité 1,0 (égalité classique), action sémantique 0,7857 et action
canonique 12 classes 0,6071 (négatif face à la règle classique 1,0) ; politique sur 60 traces :
numpy famille 0,65 vs NB 0,7 (négatif honnête), majoritaire 0,2, acte final numpy 0,7 vs NB
0,55 et majoritaire 0,6 ; décodeur symbolique 360/360 fidèle. Tous les contrôles passent.
JSON : `reports/interlingua-modele-natif.json` (JSON strict, sans NaN).

## Dispositif et API

- Module : `tools/interactions/modele_interlingua.py` (numpy, régression softmax linéaire,
  Adam pleine batch, L2, arrêt anticipé dev, déterministe). CLI inchangée :
  `python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json`
  (`mesurer(seeds=(0,1,2), n=60, n_traces=60)` ; mesure 5,19 s).
- **API conservée** : `ModeleLineaire`, `features_neutres`, `features_surface`,
  `EncodeurSemantique`, `projeter`/`decoder`, `features_action`, `InterpreteurAction`,
  `features_evenement`, `PolitiqueInteraction`, `evaluer_encodeur`, `evaluer_decodeur`,
  `evaluer_interpreteur`, `evaluer_politique`, `mesurer`, `_json_strict`, `main`.
- **Ajouts C4c** : `features_action_neutres` (filtre A1 sur tokens de surface),
  `InterpreteurAction(cible="action")`, `PolitiqueInteraction.predire_famille`,
  `evaluer_encodeur_bruite`, `evaluer_interpreteur_stratifie`, sous-section `acte_final`,
  `mesurer` enrichi (`encodeur_bruite`, `interpreteur_stratifie`, clés `controles_negatifs`
  booléennes ajoutées, limites mises à jour), CLI `--mesure` enrichie.
- Features **neutres** : sac de mots `sondes.features_texte/aplatir` ; filtres A1 conservés
  (`_CLES_METADONNEES_INTERDITES`, `_CLES_FEATURES_INTERDITES`, exception `type=document`).
  Aucune feature d'action ou d'événement ne contient de token label/classe/type/gold/capacité/
  famille/acte ; côté documents, le contrat A1 conserve le token neutre `type` de
  `type=document` (seule exception).

## Chiffres A/B (3 seeds)

| Bloc | Mesure | Classique / NB | Numpy natif | Delta |
|---|---|---|---|---|
| Encodeur propre (5 folds C3, 60×6) | test | NB 1,0 | 1,0 | 0,0 |
| Encodeur bruité C3c (`corpus_semantique_bruite`) | test | NB 1,0 | 1,0 (propre 1,0) | 0,0 ; chute 0,0 ; robustesse 1,0 |
| Décodeur symbolique (60×6) | fidélité | 360/360 = 1,0 | aucune prétention neuronale | — |
| Interpréteur — ancien split par action (36 ex., train 24/test 6) | capacité test | `actions.interpreter` 1,0 | 0,0 | −1,0 (négatif structurel) |
| Interpréteur stratifié (84 ex., 28/28/28, 12 actions vues) | capacité (3 classes) | classique 1,0 | 1,0 | 0,0 (égalité) |
| Interpréteur stratifié | action sémantique (9 labels) | classique 1,0 | 0,7857 | −0,2143 |
| Interpréteur stratifié | action canonique (12 `index_action`) | non équivalent (règle → 9 labels) | 0,6071 | — |
| Politique 60 traces (temporel 40/20, 5 familles équilibrées) | famille test | majoritaire 0,2 ; NB 0,7 | 0,65 | −0,05 vs NB ; +0,45 vs majoritaire |
| Politique 60 traces | acte final (3 classes) | majoritaire 0,6 ; NB 0,55 | 0,7 | +0,15 vs NB ; +0,1 vs majoritaire |

- **Encodeur bruité** : variantes C3c (synonymes + casse/espaces/ponctuation), gold conservé
  (`gold_conserve=true`), fuite 0. Chute 0,0 : `formats.lire` normalise la surface et les
  synonymes conservent le lexique de classe ; plafond du corpus jouet, pas une preuve en langue
  libre. Étiquettes permutées : 0,0 (chute 1,0). Déterminisme vrai.
- **Interpréteur stratifié** : `exemples_actions_stratifies()` fournit 84 exemples 28/28/28,
  toutes les 12 actions dans train/dev/test, fuite clés+ids = 0. Capacité 1,0 ; action
  sémantique 0,7857 (refus d'abstention moyen 8/28, confiance < 0,55) ; action canonique 12
  classes 0,6071 (12/28 refus). Le corpus a 12 actions canoniques mais **9 labels sémantiques
  distincts** (`domaine:verbe:cible`) car 4 actions traduction partagent le même triplet et ne
  diffèrent que par les paramètres. **Écart structurel** : l'ancien split disjoint par action
  retire les capacités test du train (0,0 par construction, capacité `traduction.traduire`
  jamais vue) ; le split stratifié voit toutes les actions et change le format entre train et
  test, ce qui mesure la généralisation de format/variante, pas l'invention d'une action.
- **Politique** : `traces_interaction(60)` = 60 traces, 96 événements, **5 familles**
  équilibrées (12 chacune ; 4 par famille en test) et **6 actes** couverts (demande 60,
  clarification 12, confirmation 12, exécution 48, refus 12, annulation 12). Split temporel
  40/20 disjoint. Numpy famille 0,65 < NB 0,7 (négatif honnête) ; exécution et annulation
  partagent le même premier événement (confusion irréductible). Acte final (dernier acte, 3
  classes) : numpy 0,7 > NB 0,55 et majoritaire 0,6. Rejeu identique et altéré différent vrais.
- **Décodeur** : `projeter`/`decoder` = baseline symbolique `formats.rendre`, fidélité 6/6
  formats (360/360), déterminisme vrai ; ce n'est **pas** un décodeur appris.

## Contrôles négatifs et transverses

- Fuite train/dev/test = 0 : encodeur propre, encodeur bruité, interpréteur stratifié,
  politique temporel disjoint ; ancien split actions disjoint.
- Étiquettes permutées : encodeur 0,0 (chute 1,0) ; corpus permuté 0,3444 (chute 0,6556) ;
  encodeur bruité 0,0 (chute 1,0) ; interpréteur stratifié capacité 0,0, action sémantique 0,0,
  action 12 classes 0,1429 ; politique famille 0,0 (chute 0,65), acte final 0,15.
- `PORT_NON_ENTRAINE` : encodeur, interpréteur (capacité et action), politique.
- `HORS_DOMAINE` : surface corrompue/hors domaine, action inconnue `voler case:0`, événement
  inconnu, seuil d'abstention forcé (encodeur, interpréteur stratifié, politique).
- Aucun accès aux labels par feature : features_action_neutres et features_evenement filtrées
  par les clés A1 ; aucun token label/classe/type/gold/capacité/famille/acte ;
  `labels_absents_features=true` dans tous les blocs.
- JSON strict `allow_nan=False`, relu sans NaN/Infinity ; schéma et `version=1` conservés.
- Tests : 12 tests (`8` existants conservés verts + `4` nouveaux), ~5,2 s (< 15 s).
  Porte : `bash tools/porte-interlingua.sh` verte.

## Limites et ce qui pourrait être faux

- `torch` absent : modèle numpy softmax linéaire seulement, pas de MLP profond ni de transformer ;
  l'« encodeur sémantique » reste `formats.lire` classique + classifieur de sac de mots.
- Corpus jouet synthétique à vocabulaire fermé : le plafond 1,0 (encodeur propre/bruité) ne
  prouve rien en langue libre ; la chute nulle au bruit est due au corpus contrôlé
  (normalisation de casse/ponctuation/espaces et synonymes de même classe), pas à une
  robustesse générale.
- Décodeur symbolique baseline `formats.rendre` : aucun apprentissage, aucune généralisation
  hors documents valides.
- Interpréteur stratifié : changement de format entre train et test et features de surface
  brutes (tokens JSON) ; l'action canonique 12 classes dépend de la construction du corpus
  (`index_action`), non identifiable par la règle classique ; les refus d'abstention réduisent
  la couverture effective.
- Politique : features du seul premier événement, 40 train / 20 test, 5 familles mais 6 actes
  non équilibrés ; exécution/annulation confondues ; refus d'abstention sur certaines surfaces
  du refus ; les chiffres peuvent changer avec un autre tirage de traces ou seuil d'abstention.
- Pas de tête DRVM/B13-T15, pas de gold humain ; résultats faux dès que corpus, seuil ou
  vocabulaire changent.
