# Le graphe des dépendances du backlog

> **Résumé.** Le **graphe** que l'index ne peut pas porter : arêtes dures, plafonds, frontière.
> **Relevé du 2026-12-21 : 51 fiches, 1 ligne ouverte sans fiche, 68 arêtes dures, 3 plafonds ;
> profondeur 5 ; frontière 4 (`A6.2`, `N2`, `N4`, `R53`).** La source est `python3 tools/verifie_backlog.py`
> (et `--tables` pour les tables par chantier) ; ce document ne recopie pas les tables.
> **Charger** avant de déclarer une dépendance ; l'état courant est dans [`../en-cours.md`](../en-cours.md).

## 1. Trois types d'arête, et pourquoi un seul ne suffit pas

| type | clé de la fiche | ce que ça veut dire | effet |
|---|---|---|---|
| **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
| **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
| **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : la contrainte est acquise |

Le graphe sépare trois questions : *puis-je coder ?* (dure), *mon chiffre peut-il être bon ?*
(douce), *qu'est-ce qui est déjà interdit ?* (fait). Les **fiches** et l'**index** portent les
statuts ; `verifie_backlog.py` confronte les deux et refuse un écart.

## 2. Le graphe

**La vue de décision** est la [carte des chantiers](../../schemas/chantiers-decision.svg) :
cinq couloirs (A, B, N, R, I), la **profondeur de dépendance** comme axe vertical, la frontière
encadrée en vert et les sources de blocage nommées en bas. Elle se régénère par
`python3 tools/carte_decisions.py --svg docs/schemas/chantiers-decision.svg`.

![Le graphe des dépendances du backlog : cinq chantiers, arêtes dures et plafonds](../../schemas/backlog-dependances.svg)

*Lecture de haut en bas ; trait plein = arête dure, pointillé = plafond, bord interrompu = bloquée
ou sans fiche. Le graphe se régénère par `python3 tools/verifie_backlog.py --svg docs/schemas/backlog-dependances.svg`.*

Quatre chiffres se lisent sur le graphe (relevé 18/12) :

- **La profondeur est 5** : `R01 → R02 → R03 → R31 → R32 → R51`.
- **La frontière fait 4 items** : `A6.2`, `N2`, `N4`, `R53` — le « jamais en attente » réel.
- **Le chemin critique passe par le banc** (`R03`) : `R04`, `R05`, `R06`, `R31`, `R51` en dépendent.
- **Le programme I est clos** (`I01–I13` mesurés) ; ses deux contrats libres historiques étaient
  `I01` et `I02`.

Les **tables par chantier** ne sont plus recopiées ici : `python3 tools/verifie_backlog.py --tables`
les génère depuis les fiches et l'index (une copie manuelle diverge au premier ajout). L'index
([`index.md`](index.md)) donne les statuts et les priorités.

## 3. La frontière : ce qui est réellement non bloqué

**Quatre items** au 21/12. Une ligne mesurée, bloquée, gelée ou sans fiche n'y figure pas.

| item | état | pourquoi c'est libre | la prochaine action |
|---|---|---|---|
| **A6.2** | partiel | A6 est le programme, pas une arête ; aucun blocage | int4 G=32 atteint **÷10 vs top-2** sur le seul corpus de référence (robustesse négative FR/EN2) ; décider le run 30B |
| **N2** | en cours | N1 acquis ; la fenêtre 1 024 (2,4759 / 2,4373) est la recette | porte propre **2,6835** (reste 0,1835) ; palier 1 v4 non validé ; 34 M RoPE évalué (refusé R2) |
| **N4** | partiel | aucune arête dure ; N2 est un plafond | **N4.11–15 mesurés** (73/80 à 78/80 ; 5 seeds 75,00 ± 2,55 ; zéro-shot 0/98) ; prochaine : **R31** |
| **R53** | à faire | priorité T nouvelle ; aucune arête dure | **T0** inventaire/alignement/banc Gutenberg au paragraphe ; puis baseline RSN |

**Ce qui n'y est pas, et pourquoi** : `A3.4`, `A5.4`, `B1.5` sont bloqués par une ressource
externe nommée ; `B10.3` attend un encodeur qui porte ; `R44` attend la vérité humaine des scans
réels ; `N5` est gelé jusqu'au verdict de R11 ; `R11/R12/R21/R31/R51/R52` ne sont pas encore levés ;
`R01–R07`, `R13`, `R41–R43`, `A2.6`, `A8.3`, `B10.2bis`, `B11.10`, `B12.10`, `N0.3b`, `I01–I13`
sont mesurés ou clos.

## 4. Les sous-items : là où un item cache deux contrats

| item | sous-items | ce qui les sépare | ordre |
|---|---|---|---|
| `R01` | `R01.1` schéma, `R01.2` parseurs et corpus | le schéma est le seul artefact dont `R02` a besoin ; les parseurs se mesurent sur le corpus | schéma d'abord |
| `R03` | `R03.1` corpus et banc minimal, `R03.2` courbe et modes | le corpus ne dépend ni de `R01` ni de `R02` ; la courbe dépend des deux | corpus préparé en parallèle ; courbe = mesure jointe avec `R02` |
| `R22` | `R22a` store, `R22b` éviction | le store précède le déclencheur ; l'éviction se règle par le gain du déclencheur | `R22a` → `R06` → `R22b` |
| `R02` + `R03.2` | une mesure jointe | deux fiches mesureraient deux fois le même chiffre | une seule fiche de résultat |

## 5. Ce que le graphe ne dit pas

- **la valeur** et **le coût** : le graphe dit ce qui est possible, pas ce qui vaut la peine ;
- **les ressources** : un item bloqué par le matériel n'est pas bloqué par le code ;
- **les dates** : il n'y en a pas, et c'est voulu.

## Voir aussi

- [L'index du backlog](index.md) — les fiches, leur statut et leur priorité.
- [La roadmap — index](../roadmap.md) — l'ordre du jour et les programmes.
- [L'état courant](../en-cours.md) — la prochaine action.
- [Le concept du lecteur](../../theorie/lecture-rapide.md) — les 14 techniques et les cinq couches.
