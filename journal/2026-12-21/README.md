# 2026-12-21

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-21/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**9 commits** · **4 session(s)** · **6 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 1 | [distribue.md](distribue.md) |
| docs | 2 | [docs.md](docs.md) |
| memoire | 1 | [memoire.md](memoire.md) |
| mesures | 1 | [mesures.md](mesures.md) |
| modele | 2 | [modele.md](modele.md) |
| portes | 2 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `2f12a41b-3b0a-4a66-9db7-d69d5f780dff` | Continue the task | 2026-12-21 09:44 | 0.9 h | [rapport](../sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/rapport.md) · [digest](../sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/digest.md) |
| `3e90c861-2b12-456d-9251-4f26ed24fa46` | Modèle fr-RSN en logique floue CPU | 2026-12-21 10:18 | 0.4 h | [rapport](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/rapport.md) · [digest](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/digest.md) |
| `40e0ebff-e131-4bc9-8561-8c483e28d8b8` | Vérification état projet vision roadmap | 2026-12-18 09:23 | 72.2 h | [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md) |
| `a1801d4d-74cf-44ec-a409-c240e11ff56c` | Reprise des chantiers FPGA | 2026-12-19 12:13 | 46.3 h | [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md) |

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
| 09:32 | `c4b315450` | PRIORITÉ T — TRADUCTION RSN/GUTENBERG : audit NON mature (format RSN/preuves 42/42, projection 300/300, 128 tests ; décodeur chrF 5,3–7,8 vs plancher 39,6 ; pas de banc Gutenberg) ; nouvelle priorité T, fiche R53 P0, roadmap T ; session DSH 85de8da3 prête (T0 inventaire/alignement/banc) ; 1 247 fiches / 1 724 JSON / 168 docs |
| 10:20 | `dbed8db06` | T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON |

## Le récit de la journée (écrit à la main)

<!-- notes -->
- **Priorité T — T0 (R53) : banc Gutenberg multilingue au paragraphe figé** — inventaire 17 œuvres / 39 fichiers / 16 paires (12 en→fr, 1 en→es, 3 en→de) + Dracula FR bloquée (fichier erroné) ; alignement Gale-Church + n-grammes rares : **26 321 paires 1:1** ; splits par chapitre/bloc 17 886/2 711/5 724 ; **plancher chrF copie source macro test 23,01** (décalée 14,69, vide 0) ; fuite exacte 0 (10 doublons + 1 quasi retirés du train) ; 15 paires banc V1 + 1 exploratoire (Pride EN→DE) ; deux exécutions → même sha256 canonique ; 17 tests. Prochaine action : **T1** baseline RSN/interlingua en→fr puis fr→en. Fiche [`rapport-traduction-rsn-t0.md`](../../reports/rapport-traduction-rsn-t0.md) · [JSON](../../reports/traduction-rsn-t0.json) · [roadmap T](../../docs/pilotage/roadmap-t-traduction.md).
- **Priorité T — T1 (R53) : baseline RSN/interlingua NÉGATIVE** — pré-enregistrement `T1-RSN-PREREG-V1` (`work/traduction-rsn/t1/prereg-t1.md`, SHA `ca2bd25e…`, 10 h 30) ; pipeline existant surface→RSN (`n1_surface`)→interlingua (`interlingua.projeter_rsn`/`deprojet_rsn` fidèle 11 180/11 180)→surface (`formats.rendre console-texte`) sur le test T0, 16 paires ×2 sens : macro V1 **plancher 23,33 · RSN 15,42 · RSN+interlingua 15,87** (delta −7,46, **0/30 directions positives**) ; contrôles : référence décalée 11,27 (28/30 directions inférieure), langue cible permutée **0/30 changement** (aucune réalisation L2), sortie vide 0 ; allemand 1,61 prédication/paragraphe et 31,45 % de sorties RSN vides ; espagnol 20,40 % ; 8 tests. Prochaine action : **T2** modules langue (analyse + réalisation) en/fr puis de/es. Fiche [`rapport-traduction-rsn-t1.md`](../../reports/rapport-traduction-rsn-t1.md) · [JSON](../../reports/traduction-rsn-t1.json) · [pré-enregistrement](../../work/traduction-rsn/t1/prereg-t1.md).
<!-- /notes -->
