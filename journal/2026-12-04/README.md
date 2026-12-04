# 2026-12-04

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-04/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**23 commits** · **4 session(s)** · **5 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| docs | 4 | [docs.md](docs.md) |
| memoire | 7 | [memoire.md](memoire.md) |
| mesures | 6 | [mesures.md](mesures.md) |
| modele | 4 | [modele.md](modele.md) |
| portes | 2 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `27b4637b-ffe3-4a94-a61c-a99716558c9d` | Chantier préféré en recherche fondamentale | 2026-12-04 12:36 | 0.1 h | [rapport](../sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/rapport.md) · [digest](../sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/digest.md) |
| `33313e24-442c-46d5-acef-7a5b38ba57cc` | Améliorer la police pour aller plus loin | 2026-12-03 22:33 | 15.1 h | [rapport](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/rapport.md) · [digest](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/digest.md) |
| `633dfc38-d48d-4cdb-8719-4d05b1441f30` | Chantier préféré en recherche fondamentale | 2026-12-03 22:25 | 16.5 h | [rapport](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/rapport.md) · [digest](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md) |
| `96ee5b99-240c-4029-b384-2af3e23e55f6` | Chantier préféré en recherche fondamentale | 2026-12-04 00:07 | 0.2 h | [rapport](../sessions/96ee5b99-240c-4029-b384-2af3e23e55f6/rapport.md) · [digest](../sessions/96ee5b99-240c-4029-b384-2af3e23e55f6/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:01 | `c3e57dbb6` | N5-k-scala — la taille n'achète pas la mémoire : à gain 1,0 le 3B lit k=2 à 0,317 contre 0,618 pour le 0,5B, mais à gain calibré (2,4) il lit 0,663 ; l'écart était l'échelle d'injection, pas la capacité |
| 00:04 | `af7e4adea` | docs — le tableau « famille auteur » avait 7 cellules d'en-tête pour 6 séparateurs : la porte tableaux refusait le tableau entier (rapport-banc-rag-contenu.md) |
| 00:13 | `b8535af06` | R2.1 — où le lecteur se trompe : les échecs de full2 sont 7 voisins, 6 anciens et 13 lointains ; à §6, 92,6 % prennent le quasi-appariement le plus proche — c'est la récence, pas la mémoire |
| 00:29 | `043c4f4d5` | Revue adverse — les cinq fiches corrigées : scala (deux échelles de gain, point 1,6 à 0,595), sonde (400 tirages, p 0,0025–0,055), r21 (~4 800 jetons, 8×, codes nus), horizon (−0,26/+0,59, z_r 1,9), pont (fréquences non sauvées) |
| 00:32 | `cba896eb2` | Revue adverse (suite) — la scala porte les deux échelles de gain dans son § 4 (1,6 → 0,595 ; 2,4 → 0,663) et non le seul point 2,4 |
| 00:46 | `b3f8c5a19` | N5-k-scala (suite) — le verdict et le § 4 portent les deux gains calibrés (1,6 → 0,595 ; 2,4 → 0,663) ; la roadmap passe à 400 regroupements (p 0,0025–0,055) |
| 02:07 | `73035ef9f` | Portes — la passe complète du 04/12 (2 h 07) : 95 vertes, 2 rouges tolérées (indice 850 s, melange 107 s) ; tableaux, document, vision, sessions et bloc-tableaux vertes |
| 02:11 | `c4fb450fa` | R2.1 — le gist gagne en retirant les entités concurrentes : fait proche sans distracteurs 96,7 %, avec deux quasi-appariements 10,0 %, loin sans 86,7 % — la distance coûte 10 points, les distracteurs 87 |
| 02:20 | `c9a480112` | R2.1 (réplication) — deux graines, 60 documents : proche sans distracteurs 95,0 %, avec deux quasi-appariements 6,7 %, loin sans 86,7 % ; la distance coûte 8 points, les distracteurs 88 |
| 02:23 | `f2f60e3f1` | R2.1 (0,5B) — le petit modèle est moins trompé par les quasi-appariements : 0,533 contre 0,067 pour le 3B ; le gist gagne sur les deux (0,967 / 0,933) |
| 02:26 | `ee6962889` | R2.1 (trois graines) — 90 documents : proche sans distracteurs 94,4 %, avec deux quasi-appariements 4,4 %, loin sans 83,4 % ; la distance coûte 11 points, les distracteurs 90 |
| 02:29 | `e16ec25ac` | Théorie — le premier pas de N6.3 n'est plus « construire la cible » mais « choisir le grain » : la sonde est positive au grain des 7 dhātu sur un 3B (R² 0,239, p 0,001) et négative sur le natif |
| 03:21 | `f8bdc0a65` | N5-contenu — la mémoire d'un jeton se perd plus vite que celle d'un scalaire : 0,725 (k=1), 0,156 (k=2), 0,075 (k=4) sur 16 classes (hasard 0,0625) ; le tampon remonte à 0,392 contre 0,945 pour le scalaire |
| 03:24 | `f826a786d` | Sonde 3B — la réserve note le premier passage à 500 tirages (rejoué à 400, le chiffre du JSON et de la commande de reproduction) |
| 11:56 | `6d9f2375a` | N6.3 — le chef v14 à 7 dhātu transfère : entraîné sur les états anglais d'un 3B, il prédit la signature V14 depuis les états français (R² +0,390, p 0,005 ; 14 atomes +0,357) ; l'appariement mélangé tombe à −0,116 — c'est l'article, pas le thème |
| 12:06 | `2c50496be` | R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (document entier 13,3 %) |
| 12:17 | `f22fb19b4` | R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines |
| 12:20 | `3b4f0c2fd` | N5-contenu (3B) — la taille porte le contenu : 0,977 (k=1) et 0,281 (k=2) contre 0,725 et 0,156 pour le 0,5B ; le tampon 0,535 contre 0,392 |
| 12:25 | `5fa053e2c` | R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 contre 0,100) ; le tampon du 3B sur 3 graines vaut 0,510 |
| 12:29 | `6cd2c6551` | Théorie — la mémoire de travail en trois régimes (écho, structure, filtre) ; et les mots réels sont plus lisibles que les ids : 0,818 / 0,193 contre 0,725 / 0,156 |
| 12:32 | `43ff5fc9b` | Roadmap — N6.3 mesuré : le chef v14 transfère (EN→FR +0,390, p 0,005 ; appariement mélangé −0,116) ; le banc de contenu gagne --dtype et --mots |
| 12:46 | `ccadce0ed` | Revue adverse (jour) — citation des bras du filtre retirée (non mesurable sans étiquette de section), n homogénéisés (2 et 3 graines), 14 modificateurs avant, bm25/filtre identiques 30/30, claims périmés corrigés |
| 12:50 | `a5d94df3f` | R2.1 — le filtre est invariant à l'ordre : fait déplacé en dernière section, il le retrouve 30/30 (première mention 0/30, bm25 3/30) ; l'élision « L'ancien » corrigée |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
