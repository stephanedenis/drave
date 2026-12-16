# I05 — Manifeste de module, domaine de validité `D` et routage

> **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I01, I02
> **Ligne de roadmap** : I0.4 · **Résultat** : [`rapport-i05-modules.md`](../../../reports/rapport-i05-modules.md) — 8 modules, routage 8/8, domaines 8/8, hors domaine 2/2, substitution 13/13, refus 7/7
> **Résumé** : Décrire chaque module (format, action, exécuteur, encodeur) par un manifeste fermé — ports, schémas, régime, permissions, coût, domaine `D`, refus — et router par domaine et par fait.
> **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [trace](../../theorie/glossaire/entrees/trace.md)

## Le besoin

Le bus est aveugle à la technologie, mais il lui faut un **registre** : quels modules existent,
avec quels ports, quels schémas, quels régimes, quelles permissions, quel coût, sur quel
**domaine de validité `D`** ils peuvent servir, et quels refus ils rendent. Sans manifeste, le
routage est implicite, un module inconnu peut être appelé par accident, et la substitution n'est
pas vérifiable. La Mixture-of-Experts de l'écosystème se fonde sur le domaine des faits (D25) :
ce manifeste en est la condition.

## Le contrat

| élément | contenu |
|---|---|
| **manifeste** | `id`, `version`, `ports` (types d'entrée/sortie), `schemas`, `regime` (`neuronal`, `flou`, `noyau`), `permissions`, `cout`, `domaine` (`D`), `refus`, `dependances` |
| **clés fermées** | une clé inconnue est **refusée**, pas tolérée ; un module inconnu est refusé |
| **routage** | par domaine `D`, par format, par action ; le routage fondé sur les faits est vérifié à l'exécution |
| **substitution** | même signature + même contrat + même trace ⇒ bloc substituable ; le consommateur ne lit que types, coût et trace |
| **coût** | mesuré par module et par appel ; la liaison paie son coût (coût total = coût_bloc + k · arêtes) |

## L'état

**Mesurée le 2026-12-16** — 8 modules (5 formats, 3 actions), **8/8** routes par
format/action, **8/8** routes par domaine `D`, **2/2** refus hors domaine, **13/13**
substitutions de même contrat, **1/1** refus de contrat différent, **7/7** refus nommés. Porte
[`porte-modules.sh`](../../../tools/porte-modules.sh) verte ; JSON
[`i05-modules.json`](../../../reports/i05-modules.json).

## Ce qui est mesuré

- couverture : chaque module déclaré résout ses ports et ses schémas ;
- taux de routages corrects sur le domaine `D` (et refus hors domaine) ;
- substitution : deux modules du même contrat donnent le même corps pour les mêmes entrées.

## Portes

1. Un manifeste valide se charge, un module inconnu ou une clé inconnue est **refusé** avec un
   code nommé ; chaque port et chaque schéma sont vérifiés au chargement.
2. Le routeur choisit un module par domaine `D` déclaré et refuse un module hors de son domaine.
3. Deux implémentations du même contrat passent le **même** test de substitution (même corps,
   annotations compatibles, même trace) ; le consommateur ne change pas.

## Contrôles négatifs

- ajouter une clé inconnue au manifeste → refus, la porte échoue si elle passe ;
- appeler un module hors de son domaine `D` → refus ;
- deux modules au même id/version mais un contrat différent → chargement refusé (collision).

## Ce qui pourrait le rendre faux

- le manifeste est une copie du code qui diverge (deux écritures à maintenir sans contrôle) ;
- le domaine `D` est déclaré mais jamais vérifié à l'exécution ;
- le routeur choisit par nom ou par ordre au lieu du domaine ;
- un module inconnu est ignoré au lieu d'être refusé.

## Étapes

1. écrire le contrat du manifeste, le schéma `drave.module` v1 et le chargeur à clés fermées ;
2. implémenter le routeur par domaine/format/action et le test de substitution ;
3. brancher deux implémentations du même format (pilote) pour prouver la substitution ;
4. brancher `porte-modules.sh` ; relier I06 (socle) et I09 (routage natif).

## Documents à écrire

- `tools/interactions/modules.*`, `tools/schemas/drave-module-*.json`, `modules.json` ;
- la fiche de résultat dans `reports/` ; une note dans `docs/implantation/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Le modèle natif](../../theorie/modele-natif.md) — le théorème d'indifférence et les types
