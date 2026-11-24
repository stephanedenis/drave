# 2026-11-24

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-11-24/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**10 commits** · **4 session(s)** · **5 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 4 | [distribue.md](distribue.md) |
| memoire | 1 | [memoire.md](memoire.md) |
| mesures | 1 | [mesures.md](mesures.md) |
| modele | 3 | [modele.md](modele.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `2abacbb9-10cb-4862-923d-18bf7068bef9` | Optimisation Drave natif par adressage Huffman | 2026-11-24 07:38 | 0.0 h | [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md) |
| `a9775987-49a7-4c03-82b1-375e8f0c5e03` | Clôturer les sessions du workspace | 2026-11-22 09:31 | 47.5 h | [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md) |
| `b241c85d-2496-429c-b70e-fb63308fca7c` | Tu es le sous-agent « | 2026-11-24 08:25 | 0.3 h | [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md) |
| `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` | Optimisation Drave natif par adressage Huffman | 2026-11-24 07:39 | 1.9 h | [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 08:06 | `87a86ead` | MOTEUR — LE DÉCODEUR RUST DE LISTE-H EST LÀ : MÊME PERPLEXITÉ QUE NUMPY (3,5843 SUR 180 OCTETS, 284,1022 SUR LE PETIT MODÈLE) ET REFUS D'UNE QUANT INCONNUE (CODE 3) ; DIAGNOSTIC — QUATRE HYPOTHÈSES TOMBENT (ROUTAGE, PAS, INIT, BUDGET), LE MASQUE CHANGE LA DYNAMIQUE ET PERSONNE NE LA REPRODUIT |
| 08:37 | `355498e3` | CAMPAGNE — LE 34 M TRANCHE (DENSE 2,0924, MASQUÉ 2,2207 : +0,128, LA PARCIMONIE PERD AU-DESSUS DE ~11 M) ; LA LOCALISATION MONTRE QUE L'ENTRÉE DU FFN PORTE L'EFFET (GATE+UP SEULS : 2,7726, MIEUX QUE LES TROIS) ET LE MIROIR À 6 000 PAS S'INVERSE (0,994 CONTRE 0,982 DE MOTS VALIDES) |
| 08:41 | `ceabf8c3` | ÉTAT — L'EN-TÊTE PASSE AU 24/11 : DÉCODEUR RUST, LE 34 M TRANCHE À ~11 M, LA LOCALISATION DIT QUE L'ENTRÉE DU FFN PORTE L'EFFET |
| 08:49 | `dc6270eb` | CORRECTION — LE BASCULEMENT N'EST PAS LA TAILLE, C'EST LA RECETTE : LE MÊME MODÈLE DE 2,76 M DONNE −0,754 (192/16/1e-3) ET +0,304 (256/32/5e-4), SOIT 1,06 BPB DE BASCULE ; LA COURBE DE CAPACITÉ ÉTAIT CONFONDUE, LE CODE D'ADRESSES N'EST PAS AFFECTÉ |
| 08:52 | `f8c49c95` | ÉTAT — LA PUCE RESPECTE LE BUDGET (3 999 MOTS) ET LE COMPTEUR DES JSON EST À JOUR |
| 08:57 | `53fb1a29` | VEILLE — INKLING 2 MINI : LA BOUCLE DU MILIEU AVEC PORTE NULLE (LE DEGRÉ DE LIBERTÉ QUI MANQUE À --recurrence-max), LA COMPTABILITÉ DES PASSES, LE NVFP4/ÉLAGAGE/TRANSITIF ; 3 EXPÉRIENCES POUR DRAVE |
| 09:05 | `7b57626d` | SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M × DEUX RECETTES) MONTRE QUE LE SIGNE SUIT LE lr (1e-3 : MASQUÉ −0,45 À −1,32 BPB ; 5e-4 : DENSE +0,28 À +0,38) ; LE MASQUE AMORTIT UN PAS TROP GRAND, AU PAS JUSTE LE DENSE GAGNE PARTOUT |
| 09:11 | `329fc727` | SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIGNE SUIT LE lr), CE QUI SURVIT EST LE CODE D'ADRESSES (−1,35 À −1,41), LE FORMAT (÷3,7 À ÷12,5, QUASI SANS PERTE) ET LES DEUX DÉCODEURS ; LA QUESTION PASSE À L'EXÉCUTION ET À LA DISTRIBUTION |
| 09:19 | `5b379db1` | EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU-DELÀ (×0,52 À 25 %, ×0,32 À 40 %), SUR CPU IL PERD ×2 ; LE GAIN ROBUSTE EST LA DISTRIBUTION (BUS ÷5 À ÷6,7) — LE FORMAT SE JUSTIFIE PAR LE BUS, PAS PAR LA QUALITÉ |
| 09:22 | `d5e8c16f` | ÉTAT — LE BUDGET REPASSE SOUS 4 000 MOTS |

## Le récit de la journée (écrit à la main)

<!-- notes -->
### Inkling 2 Mini → Drave (8 h 30 → 8 h 55)

Le sous-agent a rendu [`reports/rapport-inkling-2-mini.md`](../../reports/rapport-inkling-2-mini.md)
(249 lignes) : la boucle du **milieu** avec une **porte nulle à l'init** (le degré de liberté qui
manque à `--recurrence-max`), la comptabilité des passes, le NVFP4 (pas de FP4 sur Turing), l'élagage
(empreinte, pas lectures), le transitif natif. Trois expériences : comptabilité (1 s), boucle du
milieu (≈ 8 min GPU), transitif (≈ 6 min GPU). Vérifié : flags `--partage`/`--enseignant`/`--alpha-distill`/`--recurrence-max`/`--elagage` ; 82,9/88,4 et 354,88 M dans les fiches ; `--elagage 0.625`.
<!-- /notes -->
