# N3 — Opérations natives : de la mesure à la production

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : N · **Dépend de** : N1
> **Ligne de roadmap** : N3 · **Fiches de résultat** :
> [`n4-porte-execution`](../../../reports/rapport-n4-porte-execution.md),
> [`n4-dessin-b`](../../../reports/rapport-n4-dessin-b.md),
> [`design-H`](../../../reports/rapport-design-H-profondeur-routee.md),
> [`n3.1-etat`](../../../reports/rapport-n3.1-etat.md),
> [`n3.2a-service`](../../../reports/rapport-n3.2a-service.md),
> [`n3.3a-routes`](../../../reports/rapport-n3.3a-routes.md),
> [`n3.2b0-profondeur`](../../../reports/rapport-n3.2b0-profondeur.md),
> [`n3.3b-sparsite`](../../../reports/rapport-n3.3b-sparsite.md),
> [`n3.3c-compte`](../../../reports/rapport-n3.3c-sparsite-compte.md),
> [`n3.4a-composition`](../../../reports/rapport-n3.4a-composition.md),
> [`n3.2b1-seuil`](../../../reports/rapport-n3.2b1-seuil.md),
> [`n3.2b2-cache`](../../../reports/rapport-n3.2b2-cache.md),
> [`n3.4b-pont`](../../../reports/rapport-n3.4b-pont.md),
> [`n3.4c-placement`](../../../reports/rapport-n3.4c-placement.md),
> [`n3.4d-couverture`](../../../reports/rapport-n3.4d-couverture.md),
> [`n3.5a-deux-regions`](../../../reports/rapport-n3.5a-deux-regions.md),
> [`n3.5b-deux-processus`](../../../reports/rapport-n3.5b-deux-processus.md),
> [`n3.5c-reseau`](../../../reports/rapport-n3.5c-reseau.md),
> [`n3.5d-refus`](../../../reports/rapport-n3.5d-refus.md),
> [`n3.5e-generation`](../../../reports/rapport-n3.5e-generation.md),
> [`n3.5f-positions`](../../../reports/rapport-n3.5f-positions.md),
> [`n3.6-service-briques`](../../../reports/rapport-n3.6-service-briques.md),
> [`n3-inventaire`](../../../reports/rapport-n3-inventaire.md),
> [`n3-variante`](../../../reports/rapport-n3-variante.md),
> [`n3-route`](../../../reports/rapport-n3-route.md),
> [`n3-moteurs`](../../../reports/rapport-n3-moteurs.md),
> [`n3-court`](../../../reports/rapport-n3-court.md),
> [`profils-modele`](../../../reports/rapport-profils-modele.md).
> **Résumé** : les briques natives mesurées (k-WTA, routes, sortie précoce, pont, rejeu,
> placement) doivent **tourner dans le moteur et être gardées par une porte**, pas rester
> dans un outil.

## Le besoin

Une brique mesurée hors du moteur n'est pas une capacité du modèle : elle ne s'exécute pas en
service, et rien ne la protège d'une régression. N3 est le passage **mesure → production →
porte** des opérations natives.

## L'état

**Mesuré et couvert** — la **sortie précoce** (**−24,05 %** de temps pour **−1,61** point de
perte ; le saut de calcul existe, le saut de contenu non), le **cache** (**19,25×**), le pont,
le rejeu et le placement (A2.6). La profondeur routée (dessin B) est **exécutée par le
moteur** : **÷1,47 / ÷1,24** à profondeur 8, avec une variabilité de ±10 % ; le chemin court
entraîné est le facteur limitant (**23,19 %** contre **47,73 %** pour le long).

La **composition de service** (pont + placement + seuil) est **tenue** (N3.6) : le pont agit,
le placement reste une métadonnée, la décision à seuil est rejouable ; le saut de calcul reste
conditionnel (N3.2b2).

**Ce qui reste** : un chemin natif distribué (le placement natif est une métadonnée) et une
architecture de cache si elle existe ; la composition de service est **faite** (N3.6). N3.2a,
N3.2b0, N3.2b1 (seuil), N3.2b2 (condition K/V), N3.3a/b/c, N3.4a (composition), N3.4b (pont),
N3.4c (condition placement) et N3.6 (service : pont/placement/seuil) sont **faits**. **Vérifié le 04/11** : 17 portes de brique vertes (92 s, 0 rouge), chaîne
fiche → JSON → porte complète, inventaire exécutable ([fiche](../../../reports/rapport-n3-inventaire.md)).

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | une brique mesurée (sortie précoce, k-WTA, routes, pont, rejeu) |
| **sortie** | la brique dans le moteur, avec son seuil et sa trace |
| **coût** | le temps gagné et la perte acceptée, mesurés à chaque passe |
| **trace** | l'événement de la brique (seuil, raison, couche) est rejoué |

## Portes

1. la brique **s'exécute dans le moteur** (pas dans un outil) ;
2. elle **gagne** sur le temps ou le calcul, à perte bornée ;
3. le **rejeu** redonne la même décision (seuil, couche, raison).

## Contrôles négatifs

- désactiver la brique : le temps doit revenir (le gain disparaît) ;
- un seuil aléatoire : la perte doit exploser (le seuil porte l'information) ;
- rejeu altéré : la décision doit différer (la trace n'est pas décorative).

## Ce qui pourrait le rendre faux

- la variabilité ±10 % entre exécutions peut masquer le gain ;
- la perte mesurée sur un corpus ne dit rien d'un autre ;
- le service n'a pas le même régime que la mesure (cache, lot).

## Étapes

1. ✅ les briques mesurées (sortie précoce, cache, pont, rejeu, profondeur routée) ;
2. ✅ profondeur routée, décision à seuil et pont dans le service (N3.2b0/b1, N3.6) ; le saut
   de calcul reste conditionnel (N3.2b2) ;
3. ✅ une porte par brique (temps, perte, rejeu) — **17 portes vertes** le 04/11 11 h 32 ;
4. ✅ k-WTA et routes : même traitement (`porte-n3-routes`, `porte-n3-sparsite`, `-compte`) ;
5. ✅ **variantes, routes, moteurs, coût** (17/11) : `impl` + `contrat` (substitution **4,768e-07**
   ≤ 1e-4), `graph.routes` **exécuté** (seuil 0 = `flou` bit-exact, 10⁹ = `defaut` bit-exact),
   Rust ↔ numpy **2,980e-07** sur trois profils, `court` **0,694×** le temps — **22 portes**
   (17 au 04/11).

## Voir aussi

- [Programme N](../roadmap-n-natif.md#programme-n--le-natif-drvm-drave-n0-distillation)
- [N4 — l'usage](N4-usage-sft.md)
- [Le modèle natif](../../theorie/architecture-native.md)
