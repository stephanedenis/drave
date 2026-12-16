# I08 — Promotion par le fait, domaines `D` et versions

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : I · **Dépend de** : I05, I06, I07
> **Ligne de roadmap** : I2.2 · **Résultat** : [`rapport-i08-promotion.md`](../../../reports/rapport-i08-promotion.md) — candidats dragon (3) / à (1, refusé), patchs 4→1, 6/6 ré-encodages fidèles, extension conservatrice, 8/8 refus
> **Résumé** : La boucle patch → candidat → module promu par un **fait** mesuré, avec versionnement git et extension conservatrice — la version Drave de la boucle Panini-FS.
> **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)

## Le besoin

Un échec d'interaction, de format ou d'action doit devenir une **trace** exploitable, puis un
candidat, puis un module promu seulement si le **fait** le justifie. Sans cette boucle, les
modules s'accumulent sans provenance, les versions ne se comparent pas, et Panini-FS reste un
dictionnaire à taux au lieu d'un dictionnaire à couverture. La règle de l'écosystème : l'unité de
promotion est **le fait** ; l'utilité motive, le fait autorise (D23).

## Le contrat

| élément | contenu |
|---|---|
| **événement** | un patch (trace d'échec : contenu, écart, format/action, version) ou un résultat mesuré |
| **candidat** | fonction/motif/module proposé par la détection ; vit dans le dictionnaire avec le statut *candidat* |
| **promotion** | un candidat n'entre dans une version `Dᵢ₊₁` que s'il réduit **plusieurs contenus indépendants** et qu'un fait mesuré (porte + contrôle négatif) le justifie |
| **extension conservatrice** | `Dᵢ₊₁` ajoute des fonctions, n'en retire ni n'en modifie aucune ; l'encodeur peut les ignorer ; la taille ne peut pas augmenter |
| **version** | commit/tag git ; une archive référence le SHA du dictionnaire qui la décode ; ré-encodage vérifié avant retrait |
| **refus** | candidat sans fait → reste candidat ; fonction qui ne réduit qu'un contenu → refusée (patch déguisé) ; version absente → refus |

## L'état

**Mesurée le 2026-12-16** — `dragon` (3 contenus) promu avec fait ; `à` (1 contenu) refusé
`CANDIDAT_UNIQUE` ; patchs **4 → 1** (3 résorbés) ; ré-encodage **6/6 fidèle** ; extension
conservatrice ; version changée ; **8/8** refus nommés. Porte
[`porte-promotion.sh`](../../../tools/porte-promotion.sh) verte ; JSON
[`i08-promotion.json`](../../../reports/i08-promotion.json).

## Ce qui est mesuré

- nombre de patchs par contenu et couverture déclarée ;
- gain du candidat sur plusieurs contenus indépendants (avant/après) ;
- ré-encodage : fidélité et non-régression sur les objets existants ;
- traçabilité : chaque fait de promotion porte son dispositif, sa porte et son contrôle négatif.

## Portes

1. Un candidat sans fait mesuré reste **candidat** ; un candidat promu cite le fait, la porte et
   le contrôle négatif qui l'autorisent.
2. `Dᵢ₊₁` est une extension conservatrice : tous les objets de `Dᵢ` se ré-encodent, rétrécissent ou
   restent identiques, fidélité vérifiée ; l'ancienne version reste décodable tant qu'elle existe.
3. Un patch qui ne réduit qu'un seul contenu est refusé comme entrée de dictionnaire (c'est un
   patch déguisé).

## Contrôles négatifs

- promouvoir sans fait → refus, la porte échoue si le candidat passe ;
- retirer une fonction d'une version → la porte échoue (extension non conservatrice) ;
- évaluer le gain sur le contenu qui a révélé le patch seulement → gain nul attendu, refus.

## Ce qui pourrait le rendre faux

- la promotion est décidée par l'utilité (réduction de taille) au lieu du fait ;
- le dictionnaire devient une liste de cas particuliers (généralisation non mesurée) ;
- une version est retirée sans ré-encodage vérifié → archives indécodables ;
- le gain est mesuré sur un corpus déjà vu (circularité, I7/I18).

## Étapes

1. écrire le contrat (fait, patch, candidat, version) et le schéma `drave.promotion` v1 ;
2. implémenter la détection de contenus porteurs de patchs et l'extension conservatrice ;
3. brancher un fait mesuré (porte + contrôle négatif) sur un premier candidat réel ;
4. porter `porte-promotion.sh` ; documenter la règle public/privé et le lien git.

## Documents à écrire

- `tools/interactions/promotion.*`, `tools/schemas/drave-promotion-*.json` ;
- la fiche de résultat dans `reports/` ; une note dans `docs/implantation/socle-semantique.*`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Écosystème Panini](../../../../Panini/ECOSYSTEME.md) — D16, D17, D23, Q15, Q19, Q25
