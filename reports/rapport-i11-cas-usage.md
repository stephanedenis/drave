# I11 — Cas d'usage pilotes : morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête

> **Ligne de roadmap** : I1.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **trois tranches
> verticales** — **morpion** : 2/2 grilles invariantes, grille impossible et coup illégal refusés,
> minimax exact **12/12** parties contre hasard sans **0** perte ; **maths** : **6/6** calculs,
> **2/2** dérivées, **3/3** équations linéaires, **4/4** refus nommés ; **traduction** : **4/4**
> refus honnêtes en `natif-rsn`, **4/4** succès avec un professeur injecté, cache, refus
> `auto`/`cascade`/langue/vide ; **parité interfaces 3/3**.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; façades
> [`morpion.py`](../tools/cas_usage/morpion.py), [`maths.py`](../tools/cas_usage/maths.py),
> [`traduction.py`](../tools/cas_usage/traduction.py), mesure
> [`mesure_cas_usage.py`](../tools/cas_usage/mesure_cas_usage.py), tests
> [`test_cas_usage.py`](../tools/tests/interactions/test_cas_usage.py), JSON brut
> [`i11-cas-usage.json`](i11-cas-usage.json). Fiche :
> [`I11-cas-usage-pilotes.md`](../docs/pilotage/backlog/I11-cas-usage-pilotes.md).

## Ce qui est mesuré

### Morpion (RSN-jeu, minimax existant, stateless)

| mesure | résultat | conditions |
|---|---:|---|
| grilles équivalentes → même empreinte | **2/2** | `XOX/.../...` vs `X O X ∣ . . . ∣ . . .` ; identique à elle-même |
| grille impossible refusée | **oui** | `XOX/XOX/...` → `ETAT_INVALIDE` |
| coup illégal refusé | **oui** | case occupée `A1` → `COUP_INVALIDE` |
| coup légal appliqué | **oui** | `B2` → case 4 |
| minimax exact contre hasard | **12/12** parties | 6 graines × 2 symboles (X/O) |
| pertes de l'exact | **0** | aucune défaite |

L'état est une RSN-jeu (`{cases, taille, trait}`) revalidée par le codec à chaque coup : un état
falsifié est refusé. La décision exacte est `minimax exact (mémoïsé)` ; `hasard` est reproductible
à graine fixée ; `heuristique` est étiquetée mode dégradé.

### Maths (bloc exact `tools/bloc_maths.py`, sans `eval`)

| mesure | résultat | exemples |
|---|---:|---|
| calculs exacts | **6/6** | `1/3+1/6=1/2`, `2^{-3}=1/8`, `\sqrt{144}=12`, `2x+3` avec `x=4` → `11`, `\pi` et `\sqrt{2}` en flottant déclaré |
| dérivées | **2/2** | `x^2+3x`, `\sin{x}` |
| équations linéaires | **3/3** | `2x+3=7` → 2, `3x-1=8` → 3, `5(x-1)=10` → 3 |
| refus nommés | **4/4** | non linéaire `x^2=4`, macro inconnue `\int`, formule vide, formule > 4 096 caractères |

L'AST est rendu en JSON sans flottant (rationnels en `{num, den}`), la restitution LaTeX est
publiée et l'empreinte AST est stable. Aucune évaluation Python arbitraire : seul le parseur du
sous-ensemble LaTeX lit la formule.

### Traduction (contrat `BlocTraduction`, modes déclarés)

| mesure | résultat | conditions |
|---|---:|---|
| `natif-rsn` → refus `TRADUCTION_NON_FIDELE` | **4/4** | 4 paires/langues ; `rsn_utilisee: false` ; RSN source publiée |
| `professeur-api` avec client injecté | **4/4** | `mode: professeur-api`, `texte_cible` produit, `rsn_utilisee: false` |
| cache | **oui** | 2ᵉ appel → trace `professeur, cache: true` |
| `auto` sans client | **refus** | `PROFESSEUR_INDISPONIBLE` ou `CLE_ABSENTE` |
| `cascade` | **refus** | `MODE_NON_IMPLEMENTE` |
| langue hors pilote | **refus** | `LANGUE_NON_SUPPORTEE` (`fr/en/de/es`) |
| texte vide | **refus** | `TEXTE_VIDE` |

Le mode natif **refuse** parce que le décodeur RSN est sous le plancher chrF **39,6** : c'est la
règle du dépôt — un refus nommé plutôt qu'une sortie fausse. La RSN source (annotation
`drave.annotation` v2) est publiée comme **observation** ; le professeur n'est jamais appelé sans
client/clé (clé côté serveur uniquement).

### Parité interfaces

**3/3** : `morpion.lire` (console/exec/API → 200), `maths.calculer` (idem), `traduire` en mode
natif (console 3, HTTP 422) donnent la **même réponse canonique** par les trois chemins.

## Les contrôles négatifs

- morpion : grille impossible (`XOX/XOX/...`) → `ETAT_INVALIDE` ; coup sur case occupée →
  `COUP_INVALIDE` ; état falsifié → rejeté par le codec ;
- maths : `x^2=4` → `FORMULE_REFUSEE` (non linéaire) ; `\int x dx` → `FORMULE_REFUSEE` ;
  formule vide / > 4 096 caractères → refus ;
- traduction : `natif` ne produit **jamais** de `texte_cible` ; `professeur` sans client/clé →
  refus de dépendance ; `cascade` non implémenté → refus ;
- aucune clé API n'est lue ni affichée par les tests (le professeur est un client injecté).

## Ce qui pourrait le rendre faux

- **morpion** : le test exact contre hasard est limité à 12 parties et un seul ordre de tour
  (6 graines × 2 symboles) ; le minimax est déjà couvert par `porte-jeux` sur le jeu résolu
  (valeur 0 depuis la grille vide).
- **maths** : le sous-ensemble LaTeX reste petit (pas d'intégrale, somme, matrice, non linéaire) ;
  sympy n'est **pas** un oracle d'exécution ici — c'est l'oracle de R4.3, pas de cette façade.
- **traduction** : le professeur est un **client simulé** ; aucun appel réseau réel n'est fait.
  Le mode natif est un refus, donc la qualité de traduction native n'est pas mesurée (elle ne le
  peut pas : le décodeur est sous le plancher). Le nombre de langues pilotes est 4.
- **parité** : 3 commandes I11 sur 18 ; les 12 commandes de I10 restent mesurées séparément.
- **UI** : la page générique de I10 appelle toute commande ; les exemples de I11 sont des
  requêtes JSON (pas de formulaire dédié par cas d'usage).

## Limites nommées

- Morpion stateless : pas de session serveur ; `annuler` est porté par le client (pile d'états).
- Traduction : pas de décodage natif, pas de chrF mesuré sur cette façade ; plancher rappelé
  seulement.
- Maths : pas de simplification forte ; la dérivée est rendue telle quelle (LaTeX parenthésé).
- Pas de persistance, pas de multi-utilisateur (I12).

## Reproduire

```bash
bash tools/porte-interfaces.sh
python3 -m tools.cas_usage.mesure_cas_usage --mesure reports/i11-cas-usage.json
```

## Fichiers

- [`tools/cas_usage/morpion.py`](../tools/cas_usage/morpion.py) · [`maths.py`](../tools/cas_usage/maths.py) · [`traduction.py`](../tools/cas_usage/traduction.py).
- [`tools/cas_usage/mesure_cas_usage.py`](../tools/cas_usage/mesure_cas_usage.py) — mesure.
- [`tools/tests/interactions/test_cas_usage.py`](../tools/tests/interactions/test_cas_usage.py) — 5 tests.
- [`tools/porte-interfaces.sh`](../tools/porte-interfaces.sh) — porte I10 + I11.
