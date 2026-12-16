# I04 — Exécuteur d'actions : permissions, effets vérifiés, audit, annulation

> **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I02, I03
> **Ligne de roadmap** : I1.2 · **Résultat** : [`rapport-i04-executeur.md`](../../../reports/rapport-i04-executeur.md) — 10/10 exécutions, effets vérifiés 10/10, idempotence 10/10, annulations 4/4, refus 7/7
> **Résumé** : Exécuter une action RSN seulement après vérification des préconditions, permissions et effets, avec audit, idempotence et annulation.
> **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [trace](../../theorie/glossaire/entrees/trace.md)

## Le besoin

Une action interprétée n'est pas une action exécutée. Une action qui modifie l'état (partie, fichier,
service, message) doit vérifier ses préconditions, ses permissions, ses effets et sa réversibilité.
Aujourd'hui, rien de tel n'existe : les interfaces appellent directement les fonctions métier.
Sans exécuteur, le programme I ne peut pas promettre de sécurité ni de rejeu des actions.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | une action RSN, un état, un contexte de permissions et un budget |
| **sortie** | un état après, un compte rendu d'effets vérifiés, ou un **refus nommé** (`PRECONDITION_FAUSSE`, `PERMISSION_REFUSEE`, `CONFIRMATION_REQUISE`, `EFFET_NON_VERIFIABLE`, `BUDGET_DEPASSE`) |
| **exécution** | idempotente (même action → même effet), annulable, journalisée, bornée par le budget |
| **effets** | déclarés dans le registre de capacités (I02) et **vérifiés** après exécution ; un effet non vérifiable est refusé |
| **trace** | action, empreinte, permissions, pré/post-état, effets observés, annulation, coût |

## L'état

**Mesurée le 2026-12-16** — 10/10 exécutions, **10/10** effets vérifiés, **10/10**
idempotences, **4/4** annulations, **7/7** refus nommés, rejeu identique. Porte
[`porte-executeur.sh`](../../../tools/porte-executeur.sh) verte ; JSON
[`i04-executeur.json`](../../../reports/i04-executeur.json).

## Ce qui est mesuré

- taux d'actions exécutées dont les effets déclarés sont vérifiés ;
- taux de refus justes (permission, précondition, confirmation, budget) ;
- idempotence (deux exécutions → même état) et rejeu exact de l'audit.

## Portes

1. Une action sans permission ou sans confirmation (si effet) est **refusée** avec un code nommé ;
2. deux exécutions de la même action dans le même état donnent le **même état** et la même trace
   (idempotence), et l'annulation restaure l'état parent ;
3. un effet déclaré non vérifiable est refusé ; un effet vérifié est tracé avec sa preuve.

## Contrôles négatifs

- retirer la vérification d'effet → la porte doit échouer (effet non prouvé) ;
- exécuter deux fois sans idempotence → l'état diffère, la porte échoue ;
- accorder une permission implicite (par défaut) → refus attendu, la porte échoue si l'action passe.

## Ce qui pourrait le rendre faux

- la permission est vérifiée dans l'UI ou l'API au lieu de l'exécuteur ;
- l'effet est déclaré mais pas observé (on croit le succès sur la parole du bloc) ;
- l'annulation est partielle ou laisse des effets de bord non tracés ;
- le budget n'est pas compté, donc l'action peut boucler.

## Étapes

1. écrire le contrat, les codes de refus et un registre d'effets vérifiables ;
2. implémenter l'exécuteur minimal (in-memory) avec permissions, confirmation, audit, undo ;
3. tester les refus, l'idempotence, l'annulation et le rejeu ;
4. brancher `porte-executeur.sh` ; connecter I11 (cas d'usage) à l'exécuteur.

## Documents à écrire

- `tools/interactions/executeur.*`, `tools/schemas/drave-execution-*.json` ;
- la fiche de résultat dans `reports/` ; une note de sécurité dans `docs/implantation/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Sécurité et permissions](../../theorie/interactions-modules.md)
