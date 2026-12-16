# I06 — Socle sémantique neutre : registre d'objets, dictionnaire versionné, patchs

> **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I05
> **Ligne de roadmap** : I2.1 · **Résultat** : [`rapport-i06-socle.md`](../../../reports/rapport-i06-socle.md) — fidélité 10/10, déterminisme 10/10, traçabilité 10/10, 2 candidats, refus 7/7 ; **A14** persistance durcie (flock, fsync, 0600, déduplication, 2 processus → 32 ids sans perte, 5 tests)
> **Résumé** : Un registre d'objets neutres et un dictionnaire versionné (noyau + NIPADA + patchs) à décodage déterministe — le lien avec Panini-FS, sans objectif de compression.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrat](../../theorie/glossaire/entrees/contrat.md)

## Le besoin

Les objets neutres (corps canoniques, annotations, provenance) ne vivent aujourd'hui que dans des
fichiers ou des processus : pas de registre que l'on puisse interroger, versionner et rejouer ;
et Panini-FS (décomposition en atomes, dictionnaire noyau + NIPADA + patchs) n'a qu'un moteur
Python 7 couches et un POC round-trip texte ↔ atomes, sans interface de stockage. Il faut une
**API de registre** d'abord — pas un système de fichiers : objet = corps + annotation + provenance
+ référence de dictionnaire/SHA ; encodage flou, **décodage déterministe** ; un patch est la trace
d'un échec, stocké avec le contenu.

## Le contrat

| élément | contenu |
|---|---|
| **objet neutre** | corps canonique (empreinte SHA-256), annotation hors empreinte, provenance, référence de dictionnaire + SHA |
| **dictionnaire** | versionné : `noyau` (structures), `NIPADA` (contenus), `patchs` ; version = commit/tag git |
| **opérations** | `enregistrer`, `lire`, `encoder`, `décoder`, `versionner`, `diff` ; aucune opération ne modifie un corps |
| **déterminisme** | décodage identique à `(représentation, dictionnaire, patchs)` figés ; flou dans l'encodage |
| **patchs** | nomment le contenu et l'écart ; un contenu porteur de patchs est un candidat pour la version suivante |
| **refus** | objet inconnu, dictionnaire absent ou SHA faux, patch inconnu, format ou version inconnus |

## L'état

**Mesurée le 2026-12-16** — dictionnaire `socle-v1` (version `9379c6c6…`, 29 structures,
8 contenus) : **10/10** fidélité, **10/10** déterminisme, **10/10** traçabilité des patchs,
**2** candidats porteurs (10/10 de détection), **7/7** refus nommés. Porte
[`porte-socle.sh`](../../../tools/porte-socle.sh) verte ; JSON
[`i06-socle.json`](../../../reports/i06-socle.json).

## Ce qui est mesuré

- **fidélité** : décodage == original (test d'intégrité) ;
- **déterminisme** : même entrée → même sortie au bit près ;
- **traçabilité** : chaque patch nomme son échec ; couverture déclarée (part littérale / dictionnaire) ;
- **coût** : taille des objets, nombre de patchs, temps d'encodage/décodage.

## Portes

1. Un objet enregistré se relit à l'identique et se décode exactement avec son dictionnaire et ses patchs.
2. Un dictionnaire absent, un SHA faux ou un patch inconnu est **refusé** par un code nommé.
3. Chaque patch nomme le contenu et l'écart qu'il compense ; un contenu porteur de patchs est
   détecté comme candidat pour la version suivante.

## Contrôles négatifs

- modifier un octet du corps → l'empreinte échoue et la lecture est refusée ;
- decoder avec une autre version du dictionnaire → la fidélité échoue ou le refus est nommé ;
- supprimer le patch → le décodage échoue, il n'est pas « ignoré ».

## Ce qui pourrait le rendre faux

- **le taux de compression devient le critère** : on retient des patches particuliers (I5, Q15/Q25) ;
- un dictionnaire privé publié avec un objet (fuite, Q19) ;
- le décodage dépend d'un ordre d'itération, d'un arrondi ou d'un horodatage ;
- l'objet est un vecteur latent, pas un corps canonique.

## Étapes

1. écrire le contrat d'API et le schéma `drave.objet` v1 (objet, dictionnaire, patch) ;
2. implémenter le registre minimal (fichier/JSON d'abord) avec fidélité, déterminisme et traçabilité ;
3. importer le capital Panini-FS (POC E2) comme un codec **branché**, sans le réécrire ;
4. brancher `porte-socle.sh` ; poser la règle public/privé ; FUSE/OntoWave plus tard (I12).

## Documents à écrire

- `tools/interactions/socle.*`, `tools/schemas/drave-objet-*.json`, `docs/implantation/socle-semantique.*` ;
- la fiche de résultat dans `reports/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Écosystème Panini](../../../../Panini/ECOSYSTEME.md) — § 1.3 Panini-FS, D8, D14–D17, D24
- [Format RSN](../../implantation/format-rsn.md) — les deux identités et les 12 refus
