# I04 — Exécuteur : 10/10 exécutions, effets vérifiés 10/10, idempotence 10/10, annulations 4/4

> **Ligne de roadmap** : I1.2 · **Date** : 2026-12-16 · **Verdict** : ✅ **aucune action n'est
> exécutée sans vérification** — **10/10** exécutions (4 morpion, 4 maths, 2 traduction), **10/10**
> effets déclarés **vérifiés**, **10/10** idempotences (même action + même état → même résultat,
> `rejoue: true`), **4/4** annulations (actions annulables), **7/7** refus nommés, **rejeu**
> identique d'une séquence, audit horodaté par entrée.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; module
> [`executeur.py`](../tools/interactions/executeur.py), schéma
> [`drave-execution-v1.json`](../tools/schemas/drave-execution-v1.json), tests
> [`test_executeur.py`](../tools/tests/interactions/test_executeur.py), porte
> [`porte-executeur.sh`](../tools/porte-executeur.sh), JSON brut
> [`i04-executeur.json`](i04-executeur.json). Fiche :
> [`I04-executeur.md`](../docs/pilotage/backlog/I04-executeur.md).

## Ce qui est mesuré

| mesure | résultat | exemples |
|---|---:|---|
| exécutions | **10/10** | 4 `morpion.jouer`, 4 `maths.calculer`, 2 `traduction.traduire` |
| effets déclarés vérifiés | **10/10** | `pose_symbole` (case + symbole + empreinte), `resultat_calcule` (formule + résultat + empreinte), `texte_cible` (de/vers/longueur) |
| idempotence | **10/10** | même action sur le même état → même `etat_apres`, `rejoue: true` |
| annulations | **4/4** | les 4 actions morpion (`annulable: true`) restaurent l'état d'avant |
| refus nommés | **7/7** | permission, confirmation, effet non vérifiable, budget, précondition, annulation interdite, annulation inconnue |
| rejeu | **oui** | même séquence sur deux exécuteurs neufs → JSON identique |

**L'ordre des vérifications** : budget → permissions → confirmation → effets déclarés
vérifiables → idempotence (journal) → préconditions + handler → vérification des effets
observés. En cas de refus, l'état d'avant est rendu inchangé et `etat_apres` reste `null`.

## Les contrôles négatifs

- **sans permission** : `PERMISSION_REFUSEE`, l'état n'est pas modifié ;
- **confirmation requise** (traduction) sans `confirmation: true` : `CONFIRMATION_REQUISE` ;
- **effet non vérifiable** (traduction sans client, effet déclaré non vérifiable) :
  `EFFET_NON_VERIFIABLE` ;
- **budget 0** : `BUDGET_DEPASSE` ;
- **précondition fausse** (coup sur case occupée, formule refusée) : `PRECONDITION_FAUSSE` ;
- **annulation d'une action non annulable** (maths) : `ANNULATION_INTERDITE` ;
- **annulation inconnue** : `ANNULATION_INCONNUE` ;
- **aucun effet déclaré** : `EFFET_NON_VERIFIABLE` (refus par défaut).

## Ce qui pourrait le rendre faux

- **journal en mémoire** : l'idempotence et l'annulation valent pour un même `Executeur` ; un
  redémarrage perd le journal (pas de persistance ici — I12/I06 plus tard).
- **effets vérifiés par le handler lui-même** : la preuve est produite par le même code qui agit
  (`pose_symbole` relit la case, `resultat_calcule` relit le résultat, `texte_cible` exige un
  client) ; un vérificateur **indépendant** (recalcul par un autre bloc) reste à ajouter.
- **3 capacités seulement** : morpion, maths, traduction ; le registre d'effets est petit.
- **le handler traduction exige un client injecté** : aucun appel réseau n'est fait ; un effet
  `texte_cible` sans client est refusé, pas simulé.
- **budget en nœuds** : une seule exécution = 1 nœud ; pas de budget en octets/temps.

## Limites nommées

- Pas de persistance ni de transaction multi-actions ; pas de rollback en cascade.
- Pas de vérificateur d'effet indépendant ; la preuve est dans le handler.
- L'audit est une liste en mémoire (`audit()`), pas un fichier signé.

## Reproduire

```bash
bash tools/porte-executeur.sh
python3 -m tools.interactions.executeur --mesure reports/i04-executeur.json
```

## Fichiers

- [`tools/interactions/executeur.py`](../tools/interactions/executeur.py) — exécuteur, handlers, audit.
- [`tools/schemas/drave-execution-v1.json`](../tools/schemas/drave-execution-v1.json) — schéma.
- [`tools/tests/interactions/test_executeur.py`](../tools/tests/interactions/test_executeur.py) — 4 tests.
- [`tools/porte-executeur.sh`](../tools/porte-executeur.sh) — porte I04.
