# Le [contexte](../theorie/glossaire/entrees/contexte.md) de l'IA — ce qu'on [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md), et ce qu'on ne charge pas

> **Principe.** Le contexte est un **budget**, pas un espace gratuit : charger le **minimum** qui permet la
> tâche, jamais « pour être complet » — un document inutile à la décision est du bruit, et le bruit coûte plus
> cher que le manque.
>
> **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche ; tout le reste **à la
> demande**, par section, jamais en entier.

## Les trois niveaux

| niveau | ce qu'on charge | budget | exemples |
|---|---|---:|---|
| **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
| **T1 — à la demande** | un concept, une section, un verdict, une fiche de glossaire | **budget par document** (dans `tools/taille_documents.py`) | `docs/theorie/vision.md` · `docs/theorie/synthese/0*.md` · `reports/<fiche>.md` (verdict + section) · `docs/theorie/glossaire/0*.md` |
| **T2 — jamais en entier** | histoire, mesures brutes, archives, journaux | **0 mot par défaut** | `journal/` · `docs/archive/` · `reports/` (sauf verdict) · les documents datés |

Le **T0** est un **plafond global de 4 000 mots** : les budgets individuels sont des **maxima**, pas une somme. Un état à 2 000 mots ne laisse pas 1 200 mots de tâche ;
`taille_documents.py` calcule le T0 réel (AGENTS + en-cours + le plus gros document de tâche).

## Le protocole de chargement

1. Lire [`AGENTS.md`](../../AGENTS.md) — les règles et le routage.
2. Lire [`docs/pilotage/en-cours.md`](../pilotage/en-cours.md) — l'état courant, pas l'historique.
3. Lire **un seul** document de tâche dans [`docs/methode/`](.) — celui de la tâche.
4. Si la tâche a besoin d'un **concept**, lire le chapitre de [`docs/theorie/synthese/`](../theorie/synthese/)
   ou la page de `docs/` qui le [porte](../theorie/glossaire/entrees/porte.md) — pas les deux, pas le glossaire entier.
5. Si la tâche a besoin d'un **résultat**, lire le **verdict** de la fiche (les 10 premières lignes)
   puis **une** section ; jamais la fiche entière si elle dépasse 300 lignes.
6. Si la tâche a besoin d'un **mot**, lire sa **fiche** (`docs/theorie/glossaire/entrees/<slug>.md`, 2-3 lignes) ; sinon `grep` la famille — jamais toutes.
7. Si la tâche a besoin d'une **ligne de roadmap**, lire le **résumé exécutif** puis la section A, B, N ou R.

## Le cycle : lire, déléguer, écrire

- **Début** : `AGENTS.md` + `en-cours` (« Sessions en cours » + « Les chantiers et leurs bloquants » +
  « Ce qui reste ») + **un** document de tâche. Les sessions terminées sont dans `journal/sessions/`.
- **Pendant** : les sous-agents travaillent en parallèle ; le principal ne lit que leur **[rapport](../theorie/glossaire/entrees/rapport.md) de 10 lignes**.
- **Fin** : `en-cours` (une ligne/résultat + prochaine action), roadmap, commit ;
  `python3 tools/verifie_en_cours.py`.
- **Jamais** : charger le journal ou les rapports « pour suivre » ; `en-cours` est le seul état.

## Les budgets

Les budgets par document sont dans **`tools/taille_documents.py`**, la **source unique** ;
`python3 tools/taille_documents.py` échoue si un document **T0/T1** les dépasse. Niveaux : tableau ci-dessus ;
**documents datés** et **fiches de résultats** hors budget automatique.

> **Ne pas recopier les budgets ici** : le tableau a déjà dérivé (roadmap 8 500 au lieu de 9 000, README 1 100
> au lieu de 1 000). La source est le code, pas la prose.

> **Les sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** : elles
> ne comptent pas dans le budget. Le document les porte, la page montre le SVG.

Les documents **datés** (« Document daté » en [tête](../theorie/glossaire/entrees/tete.md)) ne se chargent **jamais**
par défaut : résumé puis section utile. Liste : `docs/README` et `DATE_DOCS` de `tools/taille_documents.py`.

Les **fiches de résultats** ne s'intègrent pas au contexte automatique : lire le **verdict** (10 premières lignes)
et **une** section ; le reste est détail de protocole.

## Ce qui n'entre jamais

- `journal/` — récit daté, y compris `sessions/` : de l'histoire, pas de l'état.
- `docs/archive/` — plans et notes conservés.
- `reports/` en entier — une fiche par question ; on cite la fiche, on ne l'avale pas.
- `docs/theorie/glossaire/` en entier — on charge la **fiche** du terme, ou on `grep` la famille.
- `reports/historique-passes-portes.md` — l'historique des passes, pas les repères courants.
- les documents datés — sauf si la tâche est **précisément** leur sujet.

## La cohésion d'un document

Un document chargeable doit :

1. **un seul sujet** — un document = une question ;
2. un **titre** et un **résumé de 3–6 lignes** dans les 15 premières lignes ;
3. dire **quand le charger** (et quand ne pas le charger) ;
4. des **sections** si > 200 lignes, un **résumé** si > 500 ;
5. **renvoyer** au lieu de recopier : état à `en-cours.md`, chiffres à `reports/`, récit au `journal/` ;
6. ne pas mélanger **théorie**, **mesures** et **histoire** dans le même fichier.

Si un document dépasse son budget, on **coupe** : un résumé + un lien, ou un découpage en sections
avec un index. On ne « compense » pas par un contexte plus grand.

## Vérifier

```bash
python3 tools/verifie_en_cours.py       # la structure et le budget de l'état
python3 tools/taille_documents.py       # la taille, les budgets, les résumés manquants
python3 tools/revue_documentation.py    # les liens, les compteurs, la cohérence
bash tools/porte-tableaux.sh            # les tableaux et les liens
```

`tools/taille_documents.py` échoue si un **T0/T1** dépasse son budget ou manque de résumé ; `reports/` (fiches)
et `journal/` sont **hors budget**.

> *Un contexte exemplaire n'est pas un contexte qui contient tout : c'est un contexte qui contient
> exactement ce qu'il faut, et qui sait où trouver le reste.*
