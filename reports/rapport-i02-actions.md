# I02 — RSN-action : 12 actions, 3 surfaces, parité 12/12, refus 8/8

> **Ligne de roadmap** : I0.2 · **Date** : 2026-12-16 · **Verdict** : ✅ **une action est une
> opération typée** — **36/36** interprétations, **12/12** parités entre trois surfaces
> (`commande-console`, `requete-http`, `evenement-ui`), **36/36** idempotences de
> l'identifiant, **8/8** refus nommés, **12/12** empreintes uniques ; **3** capacités
> déclarées (morpion, maths, traduction).
>
> **Dispositif** : CPU seul, bibliothèque standard, aucun modèle, hors ligne ; registre fermé
> [`capacites.json`](../tools/interactions/capacites.json), module
> [`actions.py`](../tools/interactions/actions.py), schémas
> [`drave-action-v1.json`](../tools/schemas/drave-action-v1.json) et
> [`drave-capacites-v1.json`](../tools/schemas/drave-capacites-v1.json) ; tests
> [`test_actions.py`](../tools/tests/interactions/test_actions.py) ; porte
> [`porte-action.sh`](../tools/porte-action.sh) ; JSON brut
> [`i02-actions.json`](i02-actions.json). Fiche :
> [`I02-actions.md`](../docs/pilotage/backlog/I02-actions.md).

## La question

Une demande de surface (commande console, requête HTTP, événement UI) peut-elle devenir une
**action RSN** identique — même corps, même empreinte — avec préconditions, effets, permissions,
confirmation, idempotence et annulation **déclarés par une capacité**, et un refus nommé pour
tout le reste ?

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| capacités déclarées | **3** | `morpion.jouer`, `maths.calculer`, `traduction.traduire` |
| actions testées | **12** | 4 morpion, 4 maths, 4 traduction (`_actions_mesure`) |
| surfaces | **3** | `commande-console`, `requete-http`, `evenement-ui` |
| interprétations réussies | **36/36** | 12 actions × 3 surfaces |
| **parité** entre surfaces | **12/12** | même action via 3 surfaces → même empreinte |
| idempotence de l'identifiant | **36/36** | même surface interprétée deux fois → même empreinte |
| empreintes uniques | **12/12** | aucune collision entre actions distinctes |
| refus nommés | **8/8** | verbe inconnu, cible invalide, paramètre manquant/invalide/inconnu, format inconnu/illisible, clé inconnue |

**Ce que « parité » veut dire.** L'action canonique est le corps
`{domaine, nature:"action", verbe, cible, parametres}` ; les synonymes (`play`, `placer`,
`coup` → `jouer`) sont résolus vers le **verbe canonique** de la capacité. La surface (format,
langue, source) vit dans l'**annotation**, hors empreinte : trois surfaces équivalentes
donnent le même corps et la même empreinte. L'enveloppe transporte la capacité retenue, le
statut `hypothese`, les préconditions, effets, permissions, confirmation, idempotence et
annulation ; l'exécution n'est **pas** cette fiche (I04).

## Les contrôles négatifs

- **verbe inconnu** (`voler case:0`) → `ACTION_INCONNUE` ;
- **cible invalide** (`jouer case:9`) → `CIBLE_INVALIDE` ;
- **paramètre manquant** (`traduire texte de=fr vers=en`) → `PARAMETRE_MANQUANT` ;
- **paramètre hors vocabulaire** (`mode=magique`) → `PARAMETRE_INVALIDE` ;
- **paramètre inconnu** (`foo=1`) → `PARAMETRE_INCONNU` ;
- **format inconnu** → `FORMAT_ACTION_INCONNU` ;
- **JSON illisible / clé inconnue** → `FORMAT_ILLISIBLE` ;
- **registre fermé** : une capacité inconnue ou une clé de capacité inconnue est refusée au
  chargement ;
- **aucune exécution** : le statut reste `hypothese` (I04 exigera permissions et effets).

## Ce qui pourrait le rendre faux

- **corpus synthétique** : 12 actions choisies, 3 capacités ; ce n'est pas la couverture de
  toutes les actions possibles.
- **la parité est interne au codec** : la même bibliothèque interprète les trois surfaces ; un
  codec réel (un parseur de commande shell externe, une API d'un autre service) pourrait
  diverger — la porte doit être rejouée avec ces surfaces.
- **les préconditions ne sont pas évaluées** : elles sont déclarées dans l'enveloppe ; leur
  vérification est I04 (exécuteur). Une action marquée `hypothese` n'est pas exécutable.
- **le registre est un JSON écrit à la main** : une divergence entre `capacites.json` et le
  code serait invisible sans la porte ; celle-ci vérifie les clés fermées et les refus.
- **la traduction exige une confirmation** : le contrat le déclare, mais rien ne l'impose
  encore à l'exécution (I04).

**A20b — propriétés actions (16/12)** : `test_proprietes_core.py` (seed 20261216, 11 tests,
0,062 s) couvre 8 actions × 3 surfaces = 24 surfaces valides + 12 invalides + 3 paires de
synonymes : refus nommés sans exception, parité d'empreinte entre surfaces (y compris
synonymes/idempotence) ; aucun bug produit.

## Limites nommées

- Trois surfaces, trois capacités pilotes ; pas d'annulation ni d'exécution réelle ici.
- `detecte()` est heuristique (préfixe `{` → HTTP/UI, sinon console) et n'est pas utilisé
  comme contrat : l'appelant fournit le format.
- Le format `commande-console` utilise `shlex` et `clé=valeur` : pas de grammaire d'options
  complète, pas de valeurs typées hors schéma de la capacité.

## Reproduire

```bash
bash tools/porte-action.sh
python3 -m tools.interactions.actions --mesure reports/i02-actions.json
```

## Fichiers

- [`tools/interactions/actions.py`](../tools/interactions/actions.py) — RSN-action, capacités, codecs, mesure.
- [`tools/interactions/capacites.json`](../tools/interactions/capacites.json) — registre fermé des capacités.
- [`tools/schemas/drave-action-v1.json`](../tools/schemas/drave-action-v1.json) · [`drave-capacites-v1.json`](../tools/schemas/drave-capacites-v1.json) — schémas.
- [`tools/tests/interactions/test_actions.py`](../tools/tests/interactions/test_actions.py) — 5 tests.
- [`tools/porte-action.sh`](../tools/porte-action.sh) — porte I02.

**A306 (17/12)** : les 12 actions canoniques sont **toutes exécutables** : les 2 formules maths
`x^2+3x` et `sqrt(144)` (refusées faute de variables/syntaxe) deviennent `2^2+3*2` et
`\sqrt{144}` (LaTeX lu par `bloc_maths`), et la surface console quote la cible
(`shlex.quote`) pour préserver le backslash ; parité des 3 surfaces 12/12, `porte-action`
verte, `test_executeur_12_actions` et `test_actions` verts.
