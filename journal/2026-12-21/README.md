# 2026-12-21

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-21/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**7 commits** · **2 session(s)** · **5 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| docs | 2 | [docs.md](docs.md) |
| memoire | 1 | [memoire.md](memoire.md) |
| mesures | 1 | [mesures.md](mesures.md) |
| modele | 1 | [modele.md](modele.md) |
| portes | 2 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `40e0ebff-e131-4bc9-8561-8c483e28d8b8` | Vérification état projet vision roadmap | 2026-12-18 09:23 | 72.2 h | [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md) |
| `a1801d4d-74cf-44ec-a409-c240e11ff56c` | Reprise des chantiers FPGA | 2026-12-19 12:13 | 45.4 h | [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:32 | `2bb3199a9` | N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétabli) ; critère alternatif nature > 48/300 atteint, réel/50 % toujours verrou ; 1 242 fiches / 1 719 JSON |
| 00:56 | `d45925fea` | R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer contenu 0/6 → léger +1 test, pas de gain de contenu ; générateur + 2 tests CPU ; 1 243 fiches / 1 720 JSON |
| 01:48 | `a1d26e3bc` | N2 48K + N1 LR 5E-6 SEED2 — N2 48k val 2,6898 / test 2,6904 (test>val rétabli, réf. 10 époques val à 0,0063, porte 2,5 manque ~0,19, wiki appariée dégradée) ; N1 lr5e-6 seed2 reel 17/61 F1 0,5671, nature 47/300, externe 58/500, gabarits 199/193 → positif partiel répliqué nature/externe/gabarits/F1 (reel moyen 2 graines 16,5/61 sous 16k 18,5) ; 1 245 fiches / 1 722 JSON |
| 04:06 | `0113cfb9f` | PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre blocs de code markdown + test encodeur_reel n=90) et n3-court (CV 4–5 % au rejeu) → 113/2 effectif ; porte-bloc-fonctionnel verte 4 s ; 1 245 fiches / 1 722 JSON |
| 06:19 | `41c741d9c` | BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, resumer 0/6) ; N2 48k val 2,6898/test 2,6904 (test>val, réf. 10 à 0,0063, porte 2,5 manque 0,19) ; N1 lr5e-6 2 graines positif partiel répliqué (nature 57/47, externe 59/58, reel 16/17) ; 2 passes 115 corrigées → 113/2 effectif ; n3-court CV 25 % ; 1 246 fiches / 1 723 JSON |
| 06:23 | `e0c7a8ae3` | FIX en-cours — restauration après regex trop large (1 749 mots, 1 246 fiches / 1 723 JSON, bilan nuit + passe 115 113/2 effectif) |
| 07:47 | `d9119886d` | JOURNAL — synthèse automatique de la session 40e0 (nuit autonome, bilan 1 246/1 723) |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
