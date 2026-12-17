# I-7 — Parcours intégral des 6 chantiers Interlingua

**Date** : session e860c41f (branche `s/v7`) — mesure reproductible, non committée.
**Dispositif** : `tools/interactions/parcours_interlingua.py` (`parcours_integral()`,
`mesurer()`, CLI `--mesure`) enchaîne C1→C6 sur corpus jouet déterministe :
C1 objets neutres typés + annotations multiples + RSN réversible ; C2 contrat des
6 surfaces (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) via
`contrats_modules` et `formats` ; C3 `corpus_semantique(15, seed=0)`,
`corpus_actions()`, `traces_interaction(5)` ; C4 `EncodeurSemantique` (1 seed),
`InterpreteurAction`, `PolitiqueInteraction`, projection C4 sens→surface ; C5 `Socle`
+ annotations Panini, index, requête, projection, export-import temporaire exact,
vue OntoWave ; C6 action canonique neutre (`jouer case:0`) sur 3 surfaces
(proposition→qualification→exécution→audit→rejeu). Tests :
`python3 -m unittest tools.tests.interactions.test_parcours_interlingua -v`
= **3 tests OK en 1,03 s** (limite < 12 s).

## Chiffres mesurés (`reports/interlingua-parcours.json`)

- **2** objets neutres typés, **5** annotations multiples, **6** formats,
  **12** projections C2, fidélité **1.0** sur tous les formats et invariance **1.0**.
- Corpus : **15** documents, **90** exemples encodeur, **12** actions / **36** surfaces,
  **5** traces (rejeu identique et altéré détecté).
- Encodeur : prédiction correcte (`classe-a`) et refus `HORS_DOMAINE` sur surface
  hors vocabulaire ; interpréteur et politique OK.
- Socle : **2** objets + annotations, index vérifié, requête rôle `note` = 2,
  projection **12** surfaces fidèle, export-import exact, OntoWave **74** nœuds.
- Boucle C6 : **3** surfaces, **3** exécutions OK, même empreinte d'action, même
  `execution_id`/effets, audit **9** événements, rejeu identique, rejeu altéré
  détecté (`REJEU_DIVERGENT`).
- Déterminisme : **2** exécutions identiques (`runs=2`, `identiques=true`),
  temps total ≈ **0,35 s** (JSON strict, sans NaN).

## Contrôles négatifs (13/13 refus nommés)

`FORMAT_INCONNU`, `ANNOTATION_INVALIDE`, `ANNOTATION_CONFLIT`, `HORS_DOMAINE`
(action), `PARAMS_INVALIDE`, `HASH_INCOHERENT` (objet altéré), `INDEX_INVALIDE`
(index corrompu), `NON_QUALIFIEE` (proposition non qualifiée), `PROPOSITION_MODIFIEE`
(proposition altérée après qualification), `NON_QUALIFIEE` (abstention),
`ADAPTATEUR_ILLISIBLE` (export/import altéré), `REJEU_DIVERGENT` (rejeu altéré),
`HORS_DOMAINE` (encodeur). Aucune exception non gérée ; toutes capturées en code nommé.

## Limites

- Corpus synthétique jouet (vocabulaire fermé, 3 classes, 12 actions, 15 documents).
- Aucun modèle neuronal réel : pas de torch, pas de B13/T15.
- Décodeur C4 symbolique (`formats.rendre`), pas de décodeur appris.
- Parcours en mémoire + export-import local temporaire, sans FUSE ni réseau.
- Les objets sont introduits au socle via `Socle.enregistrer` (texte) + annotations
  Panini ; l'objet interlingua complet reste la référence C1 (pas de pont
  `vers_socle` directement dans un `Socle` de dictionnaire `socle-v1`).

## Ce qui pourrait être faux

- La généralisation hors corpus jouet (langage libre, classes/actions hors registre)
  n'est pas testée.
- La fidélité C2 est vérifiée sur 2 documents ; un format au cas limite (CSV/XML
  avec caractères spéciaux) pourrait échouer.
- La parité C6 porte sur une seule action canonique (`jouer case:0`) ; les autres
  verbes/domaines ne sont couverts que par les tests unitaires de la boucle.
- Les temps sont locaux et varient selon la machine ; seul l'ordre de grandeur
  (< 1 s) est stable.
