# I01 — Contrat `BlocFormat` et registre des formats

> **Statut** : mesurée · **Priorité** : P0 · **Programme** : I · **Dépend de** : —
> **Ligne de roadmap** : I0.1 · **Résultat** : [`rapport-i01-formats.md`](../../../reports/rapport-i01-formats.md) — **6 formats** (Markdown A6, XML A17, CSV A62), miroir **144/144**, invariance 24/24, sonde format 0,1667, sonde classe 1,0, 6/6 refus
> **Résumé** : Faire d'un format de présentation une **surface** comme une langue : lire et rendre par un contrat unique, sans jamais mettre le format dans le corps de la RSN.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrat](../../theorie/glossaire/entrees/contrat.md)

## Le besoin

Aujourd'hui, chaque interface écrit son format à la main (grilles de jeux, notation canonique,
HTML, JSON d'annotation) : il n'y a pas de contrat commun pour **lire** une surface de présentation
et la **rendre** depuis une RSN, ni de registre qui déclare les formats disponibles. Le même sens
ne peut donc pas être prouvé invariant d'un format à l'autre — le pendant exact de ce que la RSN a
résolu pour les langues.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | une surface (chaîne, document, événement) et un format déclaré, ou une RSN et un format cible |
| **sortie** | une RSN ou des **candidats** (`lire`) ; une surface (`rendre`) ; une confiance de détection (`détecte`) ; les capacités déclarées ; le résultat du miroir |
| **coût** | linéaire en taille de surface ; mesuré en octets, temps et étiquettes |
| **trace** | format, niveau, candidats, refus, empreinte avant/après, version du codec |
| **invariants** | canonique, séparable, typé, réversible ; le format vit dans l'**annotation**, jamais dans le corps |

## L'état

**Mesurée le 2026-12-16** — `console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv` : **144/144** miroirs exacts,
**24/24** invariants (même corps → même empreinte), **0** fuite de format dans le corps,
**0** collision ; sonde de format **0,1667** (hasard 0,1667), sonde de classe **1,0**
(hasard 0,5) ; **6/6** refus nommés. Porte [`porte-format.sh`](../../../tools/porte-format.sh)
verte ; JSON [`i01-formats.json`](../../../reports/i01-formats.json).

## Ce qui est mesuré

- **invariance** : même sens dans deux formats → même empreinte de corps et même décision ;
- **miroir** : `c(d(c(s))) = c(s)` sur le corpus de formats ;
- **neutralité + informativité** : la sonde de format échoue (chance), la sonde de classe réussit ;
- **couverture** par format et par niveau de lecture.

## Portes

1. Deux surfaces équivalentes du même objet neutre, dans deux formats différents, donnent la
   **même empreinte** et la **même décision** ; le miroir exact est mesuré sur le corpus.
2. Un format inconnu est **refusé** par un code nommé (`FORMAT_INCONNU`), sans repli silencieux.
3. La sonde de format sur le corps échoue (sous le seuil du hasard) sur un corpus équilibré par
   format ; la sonde de classe réussit.

## Contrôles négatifs

- injecter le format (ou un indice de mise en page) dans le **corps** → la sonde de format réussit
  et la porte **échoue** ;
- mélanger deux objets de sens différent dans un même corps → collision d'empreinte, la porte échoue ;
- un format qui ne rend pas la même chose après aller-retour → miroir faux, la porte échoue.

## Ce qui pourrait le rendre faux

- le corpus est déséquilibré par format (un format associé à une seule classe) ;
- le codec lit le format dans la surface **et** l'écrit dans le corps ;
- la décision dépend du format d'entrée par un chemin non tracé ;
- un format n'est testé que sur une seule forme canonique.

## Étapes

1. écrire le contrat et le schéma `drave.format` v1, le registre `formats` et le test de conformité ;
2. implémenter six formats pilotes : `console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv` ;
3. mesurer invariance, miroir, sondes ; écrire la fiche de résultat ;
4. brancher la porte `porte-format.sh` et mettre à jour roadmap/état.

## Documents à écrire

- [`docs/theorie/interactions-modules.md`](../../theorie/interactions-modules.md) § 3.1 (déjà écrit) ;
- `tools/interactions/formats.*`, `tools/schemas/drave-format-*.json`, `formats.json` ;
- la fiche de résultat dans `reports/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Jeux symboliques](../../theorie/jeux-symboliques.md) — les codecs par jeu comme précédent
