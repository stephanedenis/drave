# I02 — `RSN-action`, capacités et codecs d'action

> **Statut** : mesurée · **Priorité** : P0 · **Programme** : I · **Dépend de** : —
> **Ligne de roadmap** : I0.2 · **Résultat** : [`rapport-i02-actions.md`](../../../reports/rapport-i02-actions.md) — 3 capacités, 12 actions, 36 interprétations, parité 12/12, idempotence 36/36, 8/8 refus
> **Résumé** : Interpréter une demande en **action RSN typée** — verbe, cible, paramètres, préconditions, effets, permissions, confirmation — au lieu d'un appel de fonction ad hoc.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrat](../../theorie/glossaire/entrees/contrat.md)

## Le besoin

Les « actions » de Drave sont aujourd'hui des fonctions dispersées (`coup`, `calculer`,
`traduire`) : sans type commun, sans préconditions ni effets déclarés, sans permissions ni
traçabilité. Une UI ou une API peuvent donc exécuter sans contrat, et une proposition neuronale ne
peut pas être qualifiée ni vérifiée. Il faut un type d'action, un registre de capacités et des
codecs qui transforment une surface (commande, requête, événement) en action RSN.

## Le contrat

| élément | contenu |
|---|---|
| **corps** | `{domaine, nature: "action", verbe, cible, parametres}` — arbre typé, sans flottant |
| **enveloppe** | `préconditions`, `effets`, `permissions`, `confirmation`, `idempotence`, `annulation`, `budget`, `refus`, `trace` |
| **entrée** | une surface de demande (console, HTTP, UI) et un registre de capacités |
| **sortie** | une action RSN ou des candidats, ou un **refus nommé** (`ACTION_INCONNUE`, `CAPACITE_ABSENTE`, `PRECONDITION_FAUSSE`, `PERMISSION_REFUSEE`) |
| **coût** | constant pour l'interprétation ; l'exécution est hors de cette fiche (I04) |
| **trace** | codec utilisé, capacité retenue, préconditions vérifiées, empreinte de l'action |

## L'état

**Mesurée le 2026-12-16** — 3 capacités (`morpion.jouer`, `maths.calculer`,
`traduction.traduire`) ; 12 actions × 3 surfaces = **36/36** interprétations ; **parité 12/12**
entre `commande-console`, `requete-http`, `evenement-ui` ; **idempotence 36/36** ; **8/8**
refus nommés ; **12/12** empreintes uniques. Porte
[`porte-action.sh`](../../../tools/porte-action.sh) verte ; JSON
[`i02-actions.json`](../../../reports/i02-actions.json).

## Ce qui est mesuré

- exactitude d'interprétation : même demande en deux surfaces → même empreinte d'action ;
- taux de refus justes (action inconnue, capacité absente, précondition fausse) ;
- coût et déterminisme de l'interprétation.

## Portes

1. Deux surfaces équivalentes (commande console et requête HTTP) donnent la **même action RSN**
   et la **même empreinte** ; l'`assert` d'une même action est idempotent.
2. Une action sans capacité déclarée ou avec une précondition fausse est **refusée** avec un code
   nommé — jamais exécutée par défaut.
3. La qualification d'une proposition neuronale est obligatoire : une action non vérifiée n'est
   jamais marquée `prête`.

## Contrôles négatifs

- supprimer une précondition ou une permission → l'action doit être refusée (le test échoue s'il
  passe) ;
- demander une action hors registre → refus `ACTION_INCONNUE`, pas d'action générique ;
- injecter un paramètre de format ou de style dans le corps → la sonde d'annotation doit échouer.

## Ce qui pourrait le rendre faux

- le registre de capacités est écrit deux fois (code et manifeste) et diverge ;
- une action « passe-partout » accepte tout verbe et vide le contrat ;
- la surface d'origine (langue, format) entre dans le corps de l'action ;
- une proposition neuronale est exécutée sans passage par la qualification/vérification.

## Étapes

1. écrire le contrat, le schéma `drave.action` v1, le registre `capacites` et le test de conformité ;
2. implémenter les codecs pilotes : commande console, requête HTTP, événement UI ;
3. tester les refus nommés et l'idempotence ; écrire la fiche de résultat ;
4. brancher la porte `porte-action.sh` ; préparer I03 (interaction) et I04 (exécuteur).

## Documents à écrire

- [`docs/theorie/interactions-modules.md`](../../theorie/interactions-modules.md) § 3.2 (déjà écrit) ;
- `tools/interactions/actions.*`, `tools/schemas/drave-action-*.json`, `capacites.json` ;
- la fiche de résultat dans `reports/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Interface RSN](../../theorie/rsn-interface.md) — les cinq verbes et le tri-état
