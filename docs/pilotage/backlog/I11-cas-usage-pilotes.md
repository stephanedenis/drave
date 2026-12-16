# I11 — Cas d'usage pilotes : morpion, maths, traduction honnête

> **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I01, I02, I03, I10
> **Ligne de roadmap** : I1.1 · **Résultat** : [`rapport-i11-cas-usage.md`](../../../reports/rapport-i11-cas-usage.md) — morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction natif refusé 4/4 / professeur 4/4, parité 3/3
> **Résumé** : Trois tranches verticales qui prouvent le système de modules de bout en bout — morpion (RSN-jeu), solveur mathématique (AST exact), traduction honnête (contrat + refus nommé) — en console, API et UI.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrat](../../theorie/glossaire/entrees/contrat.md)

## Le besoin

Le système de modules a besoin de **preuves d'usage**, pas seulement de contrats : un jeu
interactif, un solveur exact et un traducteur — les trois familles d'interaction (état/jouer,
calculer, traduire) — doivent passer par le même socle, la même RSN et les mêmes interfaces. Cela
révèle les manques réels de format, d'action et d'interaction avant I06/I09.

## Le contrat

| cas d'usage | noyau réutilisé | sortie | règle |
|---|---|---|---|
| **morpion** | `tools/jeux/codecs/morpion.py`, `regles/morpion.py`, `pensee.decide_morpion` | état RSN → coup RSN → résultat ; stateless (l'état RSN est porté par le client et revalidé) | minimax exact ; grille impossible refusée ; difficulté dégradée étiquetée |
| **maths** | `tools/bloc_maths.py` (`analyse_latex`, `evaluer`, `derive`, `resous`, `vers_latex`) | AST exact → résultat (Fraction/flottant), régime déclaré, refus nommé | aucune `eval`, bornes de taille ; sympy reste oracle de test |
| **traduction** | `BlocTraduction` (nouveau contrat) | texte cible ou refus nommé ; RSN source publiée en observation | `professeur-api` **opt-in**, clé serveur, cache SHA-256 ; `natif-rsn` refuse tant que le décodeur est sous le plancher chrF |

## L'état

**Mesurée le 2026-12-16** — **morpion** : 2/2 grilles invariantes, impossible et illégal
refusés, minimax exact **12/12** sans perte ; **maths** : 6/6 calculs, 2/2 dérivées, 3/3
solutions, 4/4 refus ; **traduction** : natif refusé 4/4, professeur 4/4, cache, refus
`auto`/`cascade`/langue/vide ; **parité interfaces 3/3**. Porte
[`porte-interfaces.sh`](../../../tools/porte-interfaces.sh) verte ; JSON
[`i11-cas-usage.json`](../../../reports/i11-cas-usage.json).

## Ce qui est mesuré

- morpion : invariance (surfaces équivalentes → même RSN → même décision), exactitude minimax,
  refus des coups illégaux/grilles impossibles ;
- maths : exactitude des fractions, refus nommés (macro inconnue, non linéaire), miroir AST ;
- traduction : aucun mensonge (mode déclaré, fidélité/miroir publiés, refus `TRADUCTION_NON_FIDELE`
  en mode natif), coût et cache du professeur.

## Portes

1. Les trois cas d'usage tournent de bout en bout en console, API et UI avec la **parité**
   console/API (même empreinte de RSN et même résultat).
2. Les refus sont nommés et identiques dans les trois interfaces : coup illégal, grille impossible,
   macro inconnue, équation non linéaire, langue non supportée, mode natif non fidèle.
3. Aucune clé, aucun réseau, aucun secret côté client ; le mode hors ligne par défaut fonctionne ;
   le mode professeur exige une clé et le déclare.

## Contrôles négatifs

- coup illégal / grille impossible → refus 3↔422, jamais de correction silencieuse ;
- formule hors sous-ensemble → refus, pas de flottant inventé ;
- traduction en mode `natif-rsn` avec le décodeur actuel → **refus nommé**, jamais une sortie fausse ;
- logique déplacée dans l'UI → la parité échoue.

## Ce qui pourrait le rendre faux

- le morpion dépend d'une session serveur cachée ou ne revalide pas l'état ;
- les maths utilisent `eval` ou sympy en runtime ;
- la traduction laisse croire que le natif traduit alors qu'il refuse ;
- une interface contourne le routeur commun.

## Étapes

1. écrire les trois façades `tools/cas_usage/*.py` sur le routeur I10 ;
2. brancher console, API et UI des trois cas d'usage ;
3. écrire les tests (parité, refus, rejeu, sécurité) et les fiches ;
4. porter `porte-interfaces.sh` (I10) et la compléter avec les trois cas ; mettre l'état à jour.

## Documents à écrire

- `tools/cas_usage/*` ; schémas `drave.cas.*` v1 ;
- la fiche de résultat dans `reports/` ; un guide dans `docs/produit/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Jeux symboliques](../../theorie/jeux-symboliques.md) · [Bloc maths](../../implantation/bloc-maths.md)
- [Protocole sémantique](../../theorie/protocole-semantique.md) — plancher chrF et miroir
