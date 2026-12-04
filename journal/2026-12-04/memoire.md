# 2026-12-04 — Mémoire épisodique, consolidation, greffe

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (7)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:01 | `c3e57dbb6` | N5-k-scala — la taille n'achète pas la mémoire : à gain 1,0 le 3B lit k=2 à 0,317 contre 0,618 pour le 0,5B, mais à gain calibré (2,4) il lit 0,663 ; l'écart était l'échelle d'injection, pas la capacité | `en-cours.md`, `roadmap.md`, `memoire.md` (+30) |
| 00:13 | `b8535af06` | R2.1 — où le lecteur se trompe : les échecs de full2 sont 7 voisins, 6 anciens et 13 lointains ; à §6, 92,6 % prennent le quasi-appariement le plus proche — c'est la récence, pas la mémoire | `en-cours.md`, `README.md`, `memoire.md` (+13) |
| 02:07 | `73035ef9f` | Portes — la passe complète du 04/12 (2 h 07) : 95 vertes, 2 rouges tolérées (indice 850 s, melange 107 s) ; tableaux, document, vision, sessions et bloc-tableaux vertes | `en-cours.md`, `references-non-regression.md`, `README.md` (+10) |
| 03:21 | `f8bdc0a65` | N5-contenu — la mémoire d'un jeton se perd plus vite que celle d'un scalaire : 0,725 (k=1), 0,156 (k=2), 0,075 (k=4) sur 16 classes (hasard 0,0625) ; le tampon remonte à 0,392 contre 0,945 pour le scalaire | `en-cours.md`, `README.md`, `docs.md` (+26) |
| 11:56 | `6d9f2375a` | N6.3 — le chef v14 à 7 dhātu transfère : entraîné sur les états anglais d'un 3B, il prédit la signature V14 depuis les états français (R² +0,390, p 0,005 ; 14 atomes +0,357) ; l'appariement mélangé tombe à −0,116 — c'est l'article, pas le thème | `en-cours.md`, `README.md`, `docs.md` (+16) |
| 12:06 | `2c50496be` | R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (document entier 13,3 %) | `en-cours.md`, `roadmap.md`, `README.md` (+15) |
| 12:29 | `6cd2c6551` | Théorie — la mémoire de travail en trois régimes (écho, structure, filtre) ; et les mots réels sont plus lisibles que les ids : 0,818 / 0,193 contre 0,725 / 0,156 | `README.md`, `en-cours.md`, `carte.md` (+21) |

## Chiffres du jour

`0,818` · `0,193` · `0,725` · `0,156` · `100 %` · `94,4 %` · `4,4 %` · `93,3 %` · `13,3 %` · `118 jetons` · `0,390` · `0,005`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `27b4637b-ffe3-4a94-a61c-a99716558c9d` — Chantier préféré en recherche fondamentale (début 2026-12-04 12:36, 0.1 h) → [rapport](../sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/rapport.md) · [digest](../sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/digest.md)
- `33313e24-442c-46d5-acef-7a5b38ba57cc` — Améliorer la police pour aller plus loin (début 2026-12-03 22:33, 14.3 h) → [rapport](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/rapport.md) · [digest](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/digest.md)
- `633dfc38-d48d-4cdb-8719-4d05b1441f30` — Chantier préféré en recherche fondamentale (début 2026-12-03 22:25, 14.4 h) → [rapport](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/rapport.md) · [digest](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md)
- `96ee5b99-240c-4029-b384-2af3e23e55f6` — Chantier préféré en recherche fondamentale (début 2026-12-04 00:07, 0.2 h) → [rapport](../sessions/96ee5b99-240c-4029-b384-2af3e23e55f6/rapport.md) · [digest](../sessions/96ee5b99-240c-4029-b384-2af3e23e55f6/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-chef-v14-3b.md](../../reports/rapport-chef-v14-3b.md)
- [reports/rapport-memoire-contenu.md](../../reports/rapport-memoire-contenu.md)
- [reports/rapport-memoire-horizon.md](../../reports/rapport-memoire-horizon.md)
- [reports/rapport-memoire-scala.md](../../reports/rapport-memoire-scala.md)
- [reports/rapport-r21-gist.md](../../reports/rapport-r21-gist.md)

<!-- notes -->
## 04/12 — les corrections de la revue adverse

Trois corrections après la revue adverse des cinq fiches : la **scala** porte les deux échelles de
gain (1,6 → 0,595 ; 2,4 → 0,663 : la parité avec le 0,5B tient aux deux) ; le **R2.1** gagne
l'analyse des échecs (7 voisins, 6 anciens, 13 lointains ; à § 6, 92,6 % prennent le plus proche —
la **récence**) ; la **sonde** passe de 500 à 400 tirages, et l'horizon de N5-k est corrigé
(−0,26/+0,59, z_r 1,9, une graine du tampon à 0,64).

## 04/12, jour — trois mesures et une théorie

**N6.3 — le chef `v14` transfère.** Entraîné sur les états anglais, il prédit la signature V14 depuis
les états français (**+0,390**, p 0,005 ; 14 atomes +0,357) ; l'appariement mélangé tombe à −0,116 :
c'est l'article, pas le thème. Le premier passage donnait −17 : la standardisation du test était
apprise sur le test — corrigée, elle vient de l'entraînement.

**R2.1 — le filtre d'entités.** Le modèle résout quand les concurrents sont **adjacents** (100 %) ou
**absents** (94,4 %), pas quand du texte les **sépare** (4,4 %). Un filtre classique (23 modificateurs)
retrouve **30/30** la phrase exacte et rend **88,3 %** (3B, 60 documents) et **1,000** (0,5B) à
**118 jetons**, sans oracle.

**N5-contenu — la taille et la représentation portent le contenu.** Le 3B lit 0,977 / 0,281 contre
0,725 / 0,156 ; les mots réels 0,818 / 0,193 contre les ids. La théorie des trois régimes (écho,
structure, filtre) est dans [`docs/theorie/memoire-de-travail.md`](../../docs/theorie/memoire-de-travail.md).
<!-- /notes -->
