# 2026-11-26

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-11-26/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**5 commits** · **8 session(s)** · **4 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 1 | [distribue.md](distribue.md) |
| docs | 2 | [docs.md](docs.md) |
| memoire | 1 | [memoire.md](memoire.md) |
| mesures | 1 | [mesures.md](mesures.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `466fc2ad-b8da-4c43-9f38-97f2602b1f72` | Dépôt /home/stephane/Data13TB/stephane | 2026-11-26 18:07 | 0.3 h | [rapport](../sessions/466fc2ad-b8da-4c43-9f38-97f2602b1f72/rapport.md) · [digest](../sessions/466fc2ad-b8da-4c43-9f38-97f2602b1f72/digest.md) |
| `6ee5cc59-fc7f-48ed-b6d9-96d1d0e5fb6f` | Machine de l'utilisateur, dépôt /home/ | 2026-11-26 17:47 | 0.2 h | [rapport](../sessions/6ee5cc59-fc7f-48ed-b6d9-96d1d0e5fb6f/rapport.md) · [digest](../sessions/6ee5cc59-fc7f-48ed-b6d9-96d1d0e5fb6f/digest.md) |
| `757b47b5-f578-4090-a0a9-84794bf7e342` | Session bloquée plusieurs heures | 2026-11-26 17:08 | 4.4 h | [rapport](../sessions/757b47b5-f578-4090-a0a9-84794bf7e342/rapport.md) · [digest](../sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md) |
| `7b1200d5-7519-42c9-a1a5-e5280534055f` | Dépôt /home/stephane/Data13TB/stephane | 2026-11-26 18:13 | 0.3 h | [rapport](../sessions/7b1200d5-7519-42c9-a1a5-e5280534055f/rapport.md) · [digest](../sessions/7b1200d5-7519-42c9-a1a5-e5280534055f/digest.md) |
| `7d0c7158-6468-4100-9f31-f93490837464` | Dépôt /home/stephane/Data13TB/stephane | 2026-11-26 17:47 | 0.4 h | [rapport](../sessions/7d0c7158-6468-4100-9f31-f93490837464/rapport.md) · [digest](../sessions/7d0c7158-6468-4100-9f31-f93490837464/digest.md) |
| `8408de2b-0a9e-494e-b2d8-00fe535fb2f1` | Dépôt /home/stephane/Data13TB/stephane | 2026-11-26 17:47 | 0.5 h | [rapport](../sessions/8408de2b-0a9e-494e-b2d8-00fe535fb2f1/rapport.md) · [digest](../sessions/8408de2b-0a9e-494e-b2d8-00fe535fb2f1/digest.md) |
| `ac3f3c09-2ed3-44b7-a0ea-c3549d496796` | Dépôt /home/stephane/Data13TB/stephane | 2026-11-26 17:47 | 0.6 h | [rapport](../sessions/ac3f3c09-2ed3-44b7-a0ea-c3549d496796/rapport.md) · [digest](../sessions/ac3f3c09-2ed3-44b7-a0ea-c3549d496796/digest.md) |
| `f0a900f6-8039-4d1e-b9c5-c2526111472c` | Optimisation flux événements par coalescence | 2026-11-24 20:10 | 44.9 h | [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 18:44 | `9c7d6f999` | MOTEUR — `dp4a` VIVANT (`.s32.s32`, ×1,2–1,3, EXACT) APRÈS UN FAUX NÉGATIF DE MESURE ; 27 H DANS DEUX PAS, `garde_boucle.py` LES SIGNALE |
| 18:48 | `ff2c724cf` | JOURNAL — 27 H DANS DEUX PAS ET LE `dp4a` RETROUVÉ (ERREUR DE MESURE) ; LA RÈGLE DES 30 MIN ET LE PLAFOND À 32 768 ENTRENT DANS LES GARDES |
| 19:12 | `cb3889746` | ÉTAT — 26/11 : DP4A VIVANT ET 27 H EN DEUX PAS DANS L'ÉTAT ; PASSE CIBLÉE 9/9, PASSE COMPLÈTE ARRÊTÉE À 33/94 (À REJOUER) |
| 19:15 | `4053c4ecb` | JOURNAL — L'ÉTAT DU 26/11 RATTACHÉ (PASSE CIBLÉE 9/9, COMPLÈTE À REJOUER) |
| 19:23 | `239ebb6d5` | ÉTAT — PASSE CIBLÉE 10/10 VERTE (REGISTRE 19 h 19) ; COMPLÈTE ARRÊTÉE À 33/94, À REJOUER |

## Le récit de la journée (écrit à la main)

<!-- notes -->
**Le diagnostic.** Une session restée « coincée » des heures : deux pas de raisonnement de **8 h 47**
et **18 h 17** — 27 h —, le modèle répétant « **the » (90 % puis 98 % des mots) pendant que le délai
inter-token montait de 11 ms à 81 s. Ni outil bloqué (368 appels, 368 résultats) ni réseau (les jetons
arrivaient, de plus en plus espacés) : la porte `maxTokens` 256 000 + `reasoningEffort: max`, sans
échéance. [`tools/garde_boucle.py`](../../tools/garde_boucle.py) relit désormais une trace et signale
ces pas.

**Le retournement.** La même session avait enterré le `dp4a` sur un faux négatif : un `| head` mangeait
le code retour de `ptxas`, et la syntaxe testée (`.s8.s8`) n'existe pas. Avec `.s32.s32`, le PTX
compile, le driver charge, le SASS émet `IDP.4A.S8.S8` et le résultat est **exact**. Le gain est réel
mais petit — ×1,2–1,3 sur la tête complète, et le `dp4a` perd sur la tête réduite — : la tête n'est pas
bornée par le calcul entier (~320 GMAC/s), le goulot est le chemin de données.

**La méthode.** Trois sous-agents ont mesuré, nettoyé, outillé et écrit ; le principal a coordonné,
intégré et commité. Deux garde-fous sont entrés dans les règles : la règle des 30 min et le plafond de
sortie à 32 768 tokens.
<!-- /notes -->
