# Rapport de session — Mémoire & pont (`9a4f27c3-962c-4b60-9791-7e76d8074ba6`)

> **Session sans trace DSH** (le mandat a été ouvert hors d'une session instrumentée) : ce
> rapport est la **clôture écrite** du mandat. Il ne remplace pas les fiches — il dit ce qui
> a été livré, où, et devant quelles portes.

> **Journaux :** [le jour](../../2026-12-13/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

- **Rôle** : **Mémoire & pont** — l'usage (N5 → R2.1) et la profondeur du pont dhātu (N6.7, N6.2).
- **Ouverture** : 2026-12-04. **Clôture** : 2026-12-13 23 h 56 HNE.
- **Objectif final** : trois fiches, trois JSON, une ligne d'état par résultat, portes vertes,
  un commit par résultat.

## Ce qui est livré

| résultat | chiffre | fiche | JSON |
|---|---|---|---|
| **N5-k — l'écho de la mémoire** | r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; LoRA k=2 **0,791** ; tampon **0,945** ; les couches : **0,634** sur les 4 dernières contre **0,791** sur les 24 | [`rapport-memoire-horizon.md`](../../../reports/rapport-memoire-horizon.md) · [`rapport-memoire-scala.md`](../../../reports/rapport-memoire-scala.md) | `reports/memoire-horizon.json`, `reports/memoire-scala.json` |
| **N5-contenu** | 16 classes : **0,725** (k=1), **0,156** (k=2), **0,075** (k=4) ; mots réels **0,818 / 0,193** | [`rapport-memoire-contenu.md`](../../../reports/rapport-memoire-contenu.md) | `reports/memoire-contenu*.json` |
| **N6.7-fr — le pont tient en français** | **0,4671** contre **0,1557** (p **0,0012**) ; 319 observables, sans décomposeur anglais ; clés sales **0,3539** (p 0,0175) | [`rapport-pont-dhatu-v14-fr.md`](../../../reports/rapport-pont-dhatu-v14-fr.md) | `reports/pont-dhatu-v14-fr.json` |
| **N6.2-3B — les atomes sont dans un 3B** | 7 dhātu dans `z` : R² **+0,239**, p **0,001** ; la table **14 → 7** bat **400** regroupements dès L12 (p 0,0025–0,055) | [`rapport-sonde-atomes-3b.md`](../../../reports/rapport-sonde-atomes-3b.md) | `reports/sonde-atomes-3b.json` |

Le **contrôle négatif** est dans chaque fiche : cibles mélangées pour N5, table permutée et
couverture déclarée pour le pont, même texte en anglais pour la sonde.

## La clôture

- **Passe complète** (`work/portes/nuit-1213`, 2026-12-13 21 h 51 → 23 h 52) : **97 portes,
  95 vertes, 2 rouges tolérées** (`indice`, `melange`) ; `sessions` **verte** ; `memoire` et
  `pont` **vertes**.
- **État** : `en-cours` porte la clôture et la prochaine action des lignes ouvertes
  (A6.2, N palier 1, R J4).
- **Roadmap** : les lignes **A** (Listes close le 13/12) et **N** (Mémoire & pont close)
  portent le fait.
- **R2.1 (le gist)** a été **mesuré** le 04/12 ([fiche](../../../reports/rapport-r21-gist.md)) : le
  filtre d'entités fait **88,3 %** à **118 jetons** contre **10,0 %** au document entier ; le
  filtre ne sait pas où est le fait, et la citation reste dans la file R, avec **J4**.

## Les limites

- La courbe N5-k est mesurée sur **une famille** (Qwen2.5) et **3 à 5 graines** ; les écarts-types
  des bras entraînés sont grands (0,26 à 0,31).
- Le pont FR utilise l'artefact **V14 français** comme décomposeur ; la déclaration par un
  **tiers** et les OCR français restent à faire (N6.7).
- La sonde 3B est **corrélationnelle** : elle dit que les atomes sont lisibles dans `z`, pas
  que le modèle les utilise pour décider.
