# I03 — Protocole d'interaction : état, tours, clarification, confirmation

> **Statut** : mesurée · **Priorité** : P0 · **Programme** : I · **Dépend de** : I02
> **Ligne de roadmap** : I0.3 · **Résultat** : [`rapport-i03-interaction.md`](../../../reports/rapport-i03-interaction.md) — 36 demandes, 36 actions, 12 confirmations, invariance 12/12, clarification/annulation/interruption/budget/rejeu, 6/6 refus
> **Résumé** : Un protocole transport-agnostique `état + événement → état/action/refus` qui tient les tours, l'ambiguïté, la confirmation, l'interruption, l'annulation et l'historique.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)

## Le besoin

Les actions ont besoin d'un état : un tour, une ambiguïté à clarifier, une action à confirmer, une
interruption, une annulation, un historique rejouable. Sans protocole, chaque interface invente sa
session et sa mémoire ; l'état de la pensée (RSN plurielle, arbre d'états,
[`pensee-iterative.md`](../../theorie/pensee-iterative.md)) reste théorique. Le protocole doit être
le même en console, en API, en UI ou entre agents.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | un `État` (RSN plurielle : candidats, parent, profondeur, budget, statut, empreinte) et un `Événement` typé (surface, choix, confirmation, interruption) |
| **sortie** | `État'`, une `ActionRSN` candidate, une demande de clarification, une demande de confirmation, ou un **refus nommé** |
| **invariants** | tout état a un parent (sauf racine), une empreinte, un statut ; tout arrêt est explicite (`settled`, budget, contradiction, interruption) ; tout `settled` a une justification |
| **coût** | borné par le budget de l'état (nœuds, temps) |
| **trace** | événements, transitions, opérateur, justification, annulation, rejeu |

## L'état

**Mesurée le 2026-12-16** — 36 demandes (12 actions × 3 surfaces), **36/36** actions
fermées, **12/12** confirmations requises puis acceptées, **invariance 12/12**, clarification,
annulation, interruption, budget, **rejeu identique**, **6/6** refus nommés. Porte
[`porte-interaction.sh`](../../../tools/porte-interaction.sh) verte ; JSON
[`i03-interaction.json`](../../../reports/i03-interaction.json).

## Ce qui est mesuré

- invariance : deux surfaces d'événement équivalentes → même événement → même action/refus ;
- taux d'arrêts justifiés ; taux de clarifications nécessaires et suffisantes ;
- rejeu exact d'une séquence d'événements depuis la racine.

## Portes

1. Deux surfaces équivalentes d'une même demande donnent la **même action RSN** et le **même
   refus** ; le rejeu de la séquence redonne les mêmes états et empreintes.
2. Toute ambiguïté au-dessus du seuil produit une **clarification** ; aucune action n'est
   exécutée sur une ambiguïté non résolue.
3. Toute action à effet exige une **confirmation** (ou une permission explicite) ; l'annulation
   revient à l'état parent avec sa trace.

## Contrôles négatifs

- forcer l'exécution sans confirmation → refus, la porte échoue si l'action passe ;
- supprimer le parent ou l'empreinte d'un état → le rejeu doit échouer ;
- mélanger deux sessions → aucune fuite d'état entre sessions, la porte échoue s'il y a fuite.

## Ce qui pourrait le rendre faux

- le protocole dépend d'un transport (console, HTTP) et ne teste qu'un seul adaptateur ;
- la clarification est contournée par un choix par défaut silencieux ;
- l'annulation tronque l'historique au lieu de garder la trace ;
- l'état n'est pas hashé, donc le rejeu n'est pas vérifiable.

## Étapes

1. écrire le contrat et le schéma `drave.interaction` v1 (État, Événement, transition) ;
2. implémenter le protocole minimal avec un état en mémoire et le rejeu ;
3. écrire les tests de clarification, confirmation, annulation, interruption ;
4. brancher `porte-interaction.sh` ; brancher I10 (routeur/console/API) sur le protocole.

## Documents à écrire

- [`docs/theorie/interactions-modules.md`](../../theorie/interactions-modules.md) § 3.3 (déjà écrit) ;
- `tools/interactions/interaction.*`, `tools/schemas/drave-interaction-*.json` ;
- la fiche de résultat dans `reports/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [La pensée itérative](../../theorie/pensee-iterative.md) — états, candidats, arrêt
