# 2026-12-15

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-15/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**20 commits** · **6 session(s)** · **6 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 2 | [distribue.md](distribue.md) |
| docs | 4 | [docs.md](docs.md) |
| memoire | 3 | [memoire.md](memoire.md) |
| mesures | 4 | [mesures.md](mesures.md) |
| modele | 6 | [modele.md](modele.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `37f448dc-8a74-4934-a28b-81e60c6982c5` | Dépôt : /home/stephane/Data13TB/stepha | 2026-12-15 11:04 | 0.2 h | [rapport](../sessions/37f448dc-8a74-4934-a28b-81e60c6982c5/rapport.md) · [digest](../sessions/37f448dc-8a74-4934-a28b-81e60c6982c5/digest.md) |
| `4d291608-c11a-4f55-93f6-50448f421e4c` | Dépôt : /home/stephane/Data13TB/stepha | 2026-12-15 11:04 | 0.2 h | [rapport](../sessions/4d291608-c11a-4f55-93f6-50448f421e4c/rapport.md) · [digest](../sessions/4d291608-c11a-4f55-93f6-50448f421e4c/digest.md) |
| `53ba4aab-1cdc-42ac-8187-3473d4807293` | Tu travailles dans le dépôt | 2026-12-15 14:50 | 0.1 h | [rapport](../sessions/53ba4aab-1cdc-42ac-8187-3473d4807293/rapport.md) · [digest](../sessions/53ba4aab-1cdc-42ac-8187-3473d4807293/digest.md) |
| `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` | Avancement des travaux sans FPGA | 2026-12-14 17:27 | 29.9 h | [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md) |
| `641a6ad0-bcc0-4224-9b35-7e5a50cbca3c` | Tu travailles dans le dépôt | 2026-12-15 14:50 | 0.2 h | [rapport](../sessions/641a6ad0-bcc0-4224-9b35-7e5a50cbca3c/rapport.md) · [digest](../sessions/641a6ad0-bcc0-4224-9b35-7e5a50cbca3c/digest.md) |
| `f766fbc5-dd13-464f-b3ef-9f06723d8344` | Dépôt : /home/stephane/Data13TB/stepha | 2026-12-15 11:04 | 0.2 h | [rapport](../sessions/f766fbc5-dd13-464f-b3ef-9f06723d8344/rapport.md) · [digest](../sessions/f766fbc5-dd13-464f-b3ef-9f06723d8344/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 09:32 | `61b8a2c44` | N — critère palier 1 v3 pré-enregistré (5 prompts, 3 graines, boucle 12 o) ; N4.9 --terminateur dans sft_natif |
| 11:07 | `a7d5adaa7` | N — matin 15/12 : critère palier 1 v3 (q28 PASSE 2/3 graines), N4.9 arrêt (exact 35/40), N2 contrôles (aléatoire 2,9612, lr 2e-4 2,8170 ; 2,6835 reste le meilleur) |
| 11:15 | `b9ea9b382` | N4.10 — split par règle : 20/20 et 98/98 sur les règles vues, 0/20 et 0/98 sur les règles tenues (zéro-shot) |
| 11:23 | `5b8bd6d06` | N/A/D — 15/12 : N6.6f suite (manifeste rsn + Rust, 16/16, porte-rsn 11 cas), A8.3e (lot aligné 0,00 %, porte-flux unifié 61,9920), D (3/4 traductions DE vérifiées ; Dracula FR bloquée) |
| 13:24 | `62f7f5cce` | Portes — passe complète 15/12 : 98 portes, 95 vertes, 3 rouges (indice/melange tolérées ; tableaux corrigé et rejoué vert) ; références et lignes L/B13 rafraîchies |
| 15:04 | `57012356a` | N — modèle natif à trois niveaux fonctionnels (N1 surface, N2 RSN noyau/faits/affirmations, N3 pensée) : 16/16 critères, porte-trois-niveaux verte (99e porte) ; N1 réel miroir 28/64 (limite) |
| 15:08 | `c81db68c3` | N — modèle 3 niveaux, extension : questions naturelles surface→RSN 12/12 (36/36 variantes, 6/6 refus), bout en bout N1→N2→N3 12/12 ; banc 20/20 critères |
| 15:13 | `0309a3ccc` | N — modèle 3 niveaux étendu : 10 phrases / 30 faits / 24 requêtes / 24 questions naturelles, N1 neutre réel 61/64, 21/21 critères ; porte verte |
| 17:16 | `9113b2d63` | Portes — passe complète soir 15/12 : 99 portes, 96 vertes, 3 rouges (indice/melange tolérées ; porte-lecteur corrigée et rejouée verte) ; porte-trois-niveaux verte |
| 17:20 | `478e3fe63` | N — guide d'utilisation du modèle natif à trois niveaux (contrat, API, commandes, mesures, limites) |
| 17:24 | `6ab9a5837` | N — validation hors gold du modèle 3 niveaux : 5 phrases / 10 questions nouvelles → 10/10, test dans porte-trois-niveaux |
| 17:29 | `994cd1f9f` | N — pensée multi-saut : chaîne toit→maison→colline (profondeur 2/3/5, degré min), 29 requêtes, 22/22 critères ; hors gold 10/10 |
| 17:33 | `7de9e2480` | N — validation hors gold étendue : 10 phrases, 20 questions, 3 chaînes → 20/20 + 3/3 ; fiche, guide et porte à jour |
| 17:36 | `8931989bb` | N — banc à trois niveaux robuste sans le sous-module tools/structures (corpus réel optionnel) |
| 17:41 | `d4b8397ec` | N — prérequis tools/structures documenté (rôles), erreur claire de composition sans le sous-module |
| 17:47 | `496c33ead` | N — manifeste déclaratif du modèle 3 niveaux (N1 surface → N2 RSN → N3 pensée) + porte et guide à jour |
| 18:16 | `e3d13a445` | N1 neural — préparation : corpus synthétique surface→RSN1, SFT q28/34M, évaluations (exact, lexical, gabarit, bout en bout, QA) |
| 22:13 | `76921c79e` | N — N1 neural q28 : surface→RSN1 100 % (1000/1000) aléatoire, 99,28 % (1382/1392) lexical à lr 5e-5 16k ; 5ᵉ gabarit 99,4 % ; gabarit tenu 83,5 % ; bout en bout 400/400 ; QA neural ~15 % vs N3 symbolique 100 % |
| 22:35 | `f15b56e15` | N1 neural — hors gabarits réels 2/61 (négatif nommé) et réplication graine 2 (400/400 aléatoire, 397/400 lexical) ; fiche, JSON et docs à jour |
| 23:21 | `64224f670` | N1 neural — corpus riche (adjectifs, passé composé, relatives, pluriel, négation, adverbes) : 99,17 % en gabarit, mais 1–3/61 exact hors gabarits (parse 88–95 %) ; négatif naturel documenté |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
