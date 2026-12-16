# I03 — Interaction : 36 demandes, 12 confirmations, clarification et rejeu

> **Ligne de roadmap** : I0.3 · **Date** : 2026-12-16 · **Verdict** : ✅ **le protocole tient** —
> 36 demandes × 3 surfaces pour 12 actions, **36/36** actions fermées, **12/12** confirmations
> requises puis acceptées, **invariance 12/12** (même action par `commande-console`,
> `requete-http`, `evenement-ui`), clarification + choix, annulation, interruption, budget et
> **rejeu identique** ; **6/6** refus nommés.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; module
> [`interaction.py`](../tools/interactions/interaction.py), schéma
> [`drave-interaction-v1.json`](../tools/schemas/drave-interaction-v1.json), tests
> [`test_interaction.py`](../tools/tests/interactions/test_interaction.py), porte
> [`porte-interaction.sh`](../tools/porte-interaction.sh), JSON brut
> [`i03-interaction.json`](i03-interaction.json). Fiche :
> [`I03-interaction.md`](../docs/pilotage/backlog/I03-interaction.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| demandes d'action | **36** | 12 actions × 3 surfaces (`A._actions_mesure`) |
| actions fermées (`settled`) | **36/36** | confirmation acceptée quand la capacité l'exige |
| confirmations requises | **12** | 4 actions de traduction × 3 surfaces (`confirmation: true`) |
| invariance multi-surfaces | **12/12** | même empreinte d'action par les 3 surfaces |
| clarification | **oui** | deux candidats distincts → état `clarification` → `choix` → `settled` |
| annulation | **oui** | retour au parent, candidats vidés, trace `annulation` |
| interruption | **oui** | état `interrompu`, tout événement ultérieur refusé (`SESSION_ARRETEE`) |
| budget | **oui** | `max_noeuds=1` : 2ᵉ événement → `BUDGET_DEPASSE`, état `epuise` |
| rejeu | **oui** | même séquence sur deux sessions neuves → JSON identique |
| refus nommés | **6/6** | événement inconnu/invalide, confirmation/choix sans attente, annulation racine, action invalide |

**Les invariants de l'état** : chaque état a un `parent` (sauf la racine `s1`), une `empreinte`
(SHA-256 des empreintes des candidats triées), un `statut` parmi `ouvert`, `settled`,
`contradictoire`, `epuise`, `clarification`, `confirmation`, `interrompu`, un budget
`{noeuds, max}` et une `justification` ; tout état `settled` porte une justification non vide.

## Les contrôles négatifs

- **deux candidats sans choix** → `clarification`, aucune action n'est rendue avant `choix` ;
- **confirmation sans demande** → `CONFIRMATION_SANS_ATTENTE` ;
- **choix sans clarification** → `CHOIX_SANS_ATTENTE` ;
- **annulation à la racine** → `RIEN_A_ANNULER` ;
- **événement après interruption** → `SESSION_ARRETEE` ;
- **budget dépassé** → `BUDGET_DEPASSE` et statut `epuise` ;
- **action invalide** (`voler case:0`) → `ACTION_INCONNUE` propagé par le protocole.

## Ce qui pourrait le rendre faux

- **le protocole est en mémoire** : pas de store persistant ni de partage entre nœuds ; le rejeu
  est celui d'une séquence sur une session neuve, pas d'un état sérialisé.
- **la clarification est déclenchée par une liste de candidats fournie** : le protocole ne
  produit pas lui-même l'ambiguïté (N1/N3 la fourniraient) ; c'est le contrat de l'état
  pluriel, pas une mesure de désambiguïsation linguistique.
- **la confirmation porte sur le drapeau de la capacité** (`traduction.traduire`) : aucune
  évaluation de précondition n'est faite ici (I04).
- **l'annulation crée un nouvel état** avec le parent du parent (trace conservée) ; ce n'est
  pas un retour arrière destructif — un client qui suit `parent` doit le savoir.
- **les empreintes d'état vides se répètent** : deux états sans candidats ont la même empreinte
  (par contrat, l'empreinte d'état est le hash des candidats triés) ; l'identité du nœud reste
  son `id` et sa position dans l'arbre.

**A20b — propriétés interaction (16/12)** : `test_proprietes_core.py` couvre 10 séquences
rejouées, 18 scénarios de refus sans effet sur l'état courant, 2 refus-transitions du contrat
(`CONFIRMATION_REFUSEE`, `BUDGET_DEPASSE` créent un nouvel état comme attesté par
`test_interaction.py`), parents/statuts/empreintes, statuts terminaux, invariance d'empreinte
finale malgré des refus intercalés ; 0,062 s, aucun bug produit.

**A89 — machine d'interaction aléatoire (16/12)** : `test_machine_interaction.py` (seed
20261216, 60 séquences de 15–25 événements, **1 160 transitions** dont 367 créations d'état et
837 refus, budgets 3/7/20/50) vérifie enveloppes/refus nommés, graphe (parent, statut, empreinte,
id unique, budget), états terminaux, déterminisme de rejeu et contrôle négatif
(`EVENEMENT_INVALIDE`). Il a révélé un **bug réel** : à budget atteint, l'état `epuise` créé
avait `budget.noeuds = max_noeuds + 1` (ex. `max_noeuds=3` → `noeuds=4`, 327 occurrences) ;
**corrigé** dans `interaction.py` par `budget.noeuds = min(seq - 1, max_noeuds)` ; 4 tests
A89 + `test_interaction` + `test_proprietes_core` verts après correctif.

## Limites nommées

- Pas de session multi-utilisateur ni de persistance (I12 plus tard).
- Un seul type d'action par événement ; pas de plan multi-actions.
- Le budget compte les nœuds, pas les octets ni le temps.

## Reproduire

```bash
bash tools/porte-interaction.sh
python3 -m tools.interactions.interaction --mesure reports/i03-interaction.json
```

## Fichiers

- [`tools/interactions/interaction.py`](../tools/interactions/interaction.py) — protocole, session, mesure.
- [`tools/schemas/drave-interaction-v1.json`](../tools/schemas/drave-interaction-v1.json) — schéma.
- [`tools/tests/interactions/test_interaction.py`](../tools/tests/interactions/test_interaction.py) — 8 tests.
- [`tools/porte-interaction.sh`](../tools/porte-interaction.sh) — porte I03.
